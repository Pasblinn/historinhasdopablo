#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Save public numbers of recent short videos from a list of YouTube channels.

Uses only the official YouTube Data API v3 and the Python standard library.
The API key comes from the YOUTUBE_API_KEY environment variable.

The script stores the values exactly as the API returns them, one file per channel
and per reading. It does not compute metrics or merge channels, and it deletes readings
older than 30 days, to follow the YouTube API developer policies (III.E.2 and III.E.4):
https://developers.google.com/youtube/terms/developer-policies

Usage:
    python3 scripts/coletar.py --channels canais.csv --out dados
"""
import argparse
import csv
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

API = "https://www.googleapis.com/youtube/v3/"
CHANNEL_ID = re.compile(r"UC[A-Za-z0-9_-]{22}")
DURATION = re.compile(r"P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?")
STAMP = "%Y-%m-%dT%H%M%SZ"
PAGE = 50  # the API returns at most 50 items per request
MAX_PAGES = 4
MAX_AGE_DAYS = 30  # storage limit in the API policies
ATTEMPTS = 3
FIELDS = ["read_at", "channel_id", "language", "video_id", "title", "published_at",
          "duration_seconds", "views", "likes", "comments"]


class ApiError(Exception):
    """The API refused a request. `fatal` means the next channels would fail too."""

    def __init__(self, message, fatal):
        super().__init__(message)
        self.fatal = fatal


def call(resource, params, key, opener=urllib.request.urlopen, sleep=time.sleep):
    """GET one API resource. The key goes in a header, so it never shows up in a URL or error."""
    url = API + resource + "?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(url, headers={"X-goog-api-key": key})
    for attempt in range(1, ATTEMPTS + 1):
        try:
            with opener(request, timeout=30) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            with error:
                detail = f"{resource}: {reason(error)} (HTTP {error.code})"
            if error.code < 500:
                raise ApiError(detail, fatal=error.code != 404) from None
            problem = detail
        except (urllib.error.URLError, TimeoutError) as error:
            problem = f"{resource}: {getattr(error, 'reason', error)}"
        if attempt < ATTEMPTS:
            sleep(2 ** attempt)
    raise ApiError(problem, fatal=True)


def reason(error):
    try:
        return json.load(error)["error"]["message"]
    except (ValueError, KeyError, TypeError):
        return "sem detalhe"


def parse_time(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def parse_duration(text):
    """Turn an ISO 8601 duration such as PT1M39S into seconds."""
    match = DURATION.fullmatch(text or "")
    if not match:
        return 0
    days, hours, minutes, seconds = (int(part or 0) for part in match.groups())
    return days * 86400 + hours * 3600 + minutes * 60 + seconds


def read_channels(path):
    """Read the channel list. Bad or repeated IDs stop the run before any request is made."""
    channels = {}
    with open(path, newline="", encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            channel_id = (row.get("channel_id") or "").strip()
            if not CHANNEL_ID.fullmatch(channel_id):
                raise ValueError(f"código de canal inválido: {channel_id!r}")
            if channel_id in channels:
                raise ValueError(f"canal repetido: {channel_id}")
            channels[channel_id] = (row.get("language") or "").strip()
    if not channels:
        raise ValueError("a lista de canais está vazia")
    return channels


def upload_playlists(channel_ids, get):
    playlists = {}
    for start in range(0, len(channel_ids), PAGE):
        ids = ",".join(channel_ids[start:start + PAGE])
        data = get("channels", {"part": "contentDetails", "id": ids, "maxResults": PAGE})
        for item in data.get("items", []):
            playlists[item["id"]] = item["contentDetails"]["relatedPlaylists"]["uploads"]
    return playlists


def recent_video_ids(playlist, since, get):
    ids, token = [], None
    for _ in range(MAX_PAGES):
        params = {"part": "contentDetails", "playlistId": playlist, "maxResults": PAGE}
        if token:
            params["pageToken"] = token
        data = get("playlistItems", params)
        # Private and deleted videos come without a publication date.
        dated = [i["contentDetails"] for i in data.get("items", []) if i["contentDetails"].get("videoPublishedAt")]
        recent = [d["videoId"] for d in dated if parse_time(d["videoPublishedAt"]) >= since]
        ids += recent
        token = data.get("nextPageToken")
        # Scheduled videos can be out of order, so stop only when a full page is old.
        if not token or (dated and not recent):
            break
    return ids


def video_rows(video_ids, channel_id, language, read_at, max_seconds, get):
    rows = []
    for start in range(0, len(video_ids), PAGE):
        data = get("videos", {"part": "snippet,contentDetails,statistics", "id": ",".join(video_ids[start:start + PAGE])})
        for item in data.get("items", []):
            seconds = parse_duration(item["contentDetails"].get("duration"))
            live = item["snippet"].get("liveBroadcastContent", "none") != "none"
            if live or not 0 < seconds <= max_seconds:
                continue
            stats = item.get("statistics", {})
            rows.append({
                "read_at": read_at.isoformat(timespec="seconds"),
                "channel_id": channel_id,
                "language": language,
                "video_id": item["id"],
                "title": item["snippet"]["title"],
                "published_at": item["snippet"]["publishedAt"],
                "duration_seconds": seconds,
                # A channel can hide these numbers: keep the cell empty, never zero.
                "views": stats.get("viewCount", ""),
                "likes": stats.get("likeCount", ""),
                "comments": stats.get("commentCount", ""),
            })
    return rows


def safe_cell(value):
    """Stop spreadsheets from running a title that starts like a formula."""
    text = str(value)
    return "'" + text if text[:1] in ("=", "+", "-", "@", "\t", "\r") else text


def save(rows, folder, read_at):
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / f"{read_at.strftime(STAMP)}.csv"
    partial = target.with_suffix(".partial")
    with open(partial, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, FIELDS)
        writer.writeheader()
        writer.writerows({**row, "title": safe_cell(row["title"])} for row in rows)
    os.replace(partial, target)
    return target


def expired_files(out, now):
    """List readings past the storage limit. Only files named by this script are considered."""
    found = []
    for file in sorted(Path(out).glob("UC*/*.csv")):
        try:
            taken = datetime.strptime(file.stem, STAMP).replace(tzinfo=timezone.utc)
        except ValueError:
            continue
        if CHANNEL_ID.fullmatch(file.parent.name) and now - taken > timedelta(days=MAX_AGE_DAYS):
            found.append(file)
    return found


def collect(channels, out, days, max_seconds, now, get, log=print):
    """Read every channel and return the IDs that failed."""
    failed = []
    playlists = upload_playlists(list(channels), get)
    for channel_id, language in channels.items():
        if channel_id not in playlists:
            log(f"{channel_id}: canal não encontrado")
            failed.append(channel_id)
            continue
        try:
            ids = recent_video_ids(playlists[channel_id], now - timedelta(days=days), get)
            rows = video_rows(ids, channel_id, language, now, max_seconds, get)
        except ApiError as error:
            if error.fatal:
                raise
            log(f"{channel_id}: {error}")
            failed.append(channel_id)
            continue
        save(rows, Path(out) / channel_id, now)
        log(f"{channel_id}: {len(rows)} vídeos")
    return failed


def main(argv=None):
    parser = argparse.ArgumentParser(description="Guarda os números públicos dos vídeos curtos recentes de cada canal.")
    parser.add_argument("--channels", required=True, help="arquivo CSV com a lista de canais")
    parser.add_argument("--out", default="dados", help="pasta de saída (padrão: dados)")
    parser.add_argument("--days", type=int, default=14, help="quantos dias para trás (padrão: 14)")
    parser.add_argument("--max-seconds", type=int, default=180, help="duração máxima do vídeo (padrão: 180)")
    parser.add_argument("--dry-run", action="store_true", help="só mostra o que seria lido e apagado")
    args = parser.parse_args(argv)

    now = datetime.now(timezone.utc)
    try:
        channels = read_channels(args.channels)
    except (OSError, ValueError) as error:
        print(f"Não deu para ler a lista: {error}", file=sys.stderr)
        return 2

    old = expired_files(args.out, now)
    if args.dry_run:
        print(f"{len(channels)} canais na lista, {len(old)} leituras com mais de {MAX_AGE_DAYS} dias para apagar")
        for file in old:
            print(f"  {file}")
        return 0

    key = os.environ.get("YOUTUBE_API_KEY", "").strip()
    if not key:
        print("Falta a chave: defina YOUTUBE_API_KEY no terminal.", file=sys.stderr)
        return 2

    for file in old:
        file.unlink(missing_ok=True)
    if old:
        print(f"{len(old)} leituras com mais de {MAX_AGE_DAYS} dias apagadas")

    try:
        failed = collect(channels, args.out, args.days, args.max_seconds, now,
                         lambda resource, params: call(resource, params, key))
    except ApiError as error:
        print(f"Parei: {error}", file=sys.stderr)
        return 2
    print(f"Pronto: {len(channels) - len(failed)} canais lidos, {len(failed)} com falha")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
