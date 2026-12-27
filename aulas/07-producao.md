# Aula 7. Produção

[← Aula 6](06-imagem-e-som.md) · [Início do curso](../README.md) · [Aula 8 →](08-publicacao-e-seguranca.md)

**Módulo:** Criar · **Leitura:** 4 min

Com o roteiro aprovado, o vídeo sai em sete passos. Cada um só começa quando o anterior foi conferido, porque erro de roteiro descoberto no vídeo pronto custa o vídeo inteiro.

**Nesta aula você vai:**

- transformar o roteiro em vídeo, passo a passo
- conhecer opções de ferramentas, inclusive gratuitas
- conferir o vídeo antes de publicar

**Você precisa de:** um roteiro aprovado. Os comandos são opcionais e pedem o FFmpeg instalado.

```mermaid
flowchart TD
    A[Roteiro aprovado] --> B[1. Voz]
    B --> C[2. Hora de cada palavra]
    C --> D[3. Lista de planos]
    D --> E[4. Folha de imagens paradas]
    E --> F{Está tudo na tela?}
    F -- Não --> D
    F -- Sim --> G[5. Vídeo e som]
    G --> H{6. Conferência passou?}
    H -- Não --> D
    H -- Sim --> I[7. Título, descrição e fila]
```

## Ferramentas

| Para quê | O que usamos | Opção aberta para começar |
| --- | --- | --- |
| Voz | Serviço pago enquanto o crédito cobre a história inteira nos três idiomas. Senão, a história toda com voz gratuita | [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M), licença Apache 2.0 |
| Hora de cada palavra | Reconhecimento de fala | [Whisper](https://github.com/openai/whisper) ou [faster-whisper](https://github.com/SYSTRAN/faster-whisper), licença MIT |
| Desenho e animação | Código próprio, que não publicamos | Editor de vídeo ou de animação que você já conhece |
| Montagem, volume e conferência | [FFmpeg](https://ffmpeg.org/), gratuito, por linha de comando | O mesmo |

O nosso processo usa ferramentas de IA para voz e produção. As regras de aviso estão na [Aula 9](09-autenticidade-e-monetizacao.md#uso-de-ferramentas-de-ia).

Não testamos fazer o mesmo só com um editor comum. Pela lógica dos passos deve funcionar, com mais trabalho manual.

## 1. Voz

- Gere a história inteira e ouça do começo ao fim.
- **Não misture vozes.** Uma história usa o mesmo tipo de voz nos três idiomas. Senão, você não sabe se a diferença veio da voz.
- Aperte os silêncios. Pausa maior que 0,6 segundo só antes da virada.
- A página do Kokoro avisa que idiomas fora do inglês podem ter menos qualidade. Ouça antes de adotar.
- Nunca copie a voz de uma pessoa sem autorização dela.

## 2. Hora de cada palavra

O reconhecimento de fala devolve o segundo exato de cada palavra. Isso comanda a animação e a legenda, e também mostra palavra engolida ou trocada.

Se o programa entendeu uma palavra errada, desconfie primeiro da voz: uma pessoa também pode entender errado.

## 3. Lista de planos

A regra que mais importa: **o que é dito aparece na tela na hora em que é dito**. Falou "sanduíche", o sanduíche está lá.

1. Divida o roteiro em planos. Um plano é uma cena sem corte.
2. Para cada plano, liste personagem, lugar, objeto e ação.
3. Amarre cada entrada em cena à palavra que a chama. Se a palavra não existir no áudio, trate como erro.
4. Mude alguma coisa na tela a cada 1 a 1,5 segundo e corte de plano a cada 2 a 4 segundos.

## 4. Folha de imagens paradas

Antes do vídeo inteiro, gere uma folha com 12 imagens e olhe parado. É mais rápido que gerar tudo e já mostra boa parte dos defeitos: objeto fora de hora, peça flutuando, legenda em cima de rosto.

## 5. Vídeo e som

As medidas de som estão na [Aula 6](06-imagem-e-som.md#som).

**Peso no computador.** Gerar vídeo consome muita memória. Em 24/12 rodamos várias gerações juntas no computador do dia a dia, passamos de 90 GB de memória em uso e ele travou. O que mudou:

- Um vídeo por vez, em um segundo computador que fica ligado.
- O programa de desenho libera a memória a cada quadro e é encerrado se passar de um limite.
- A função de suspender fica desligada nesse computador.

Com isso, um vídeo de 100 segundos sai em pouco mais de 2 minutos.

## 6. Conferência

Assista uma vez com som e uma vez sem. Reprove se encontrar qualquer item:

- [ ] Algo é dito e não aparece.
- [ ] Nada muda na tela por mais de 1,5 segundo.
- [ ] Legenda ou botões do aplicativo cobrem um rosto.
- [ ] Texto cortado, peça flutuando, fundo com buraco.
- [ ] Silêncio sem motivo ou palavra engolida.
- [ ] O final não responde à primeira frase.

## 7. Título, descrição e fila

- Título de 45 a 90 letras, que promete a regra sem entregar o final.
- O título não repete a primeira frase falada.
- No máximo 1 emoji.
- Descrição própria, de 2 a 4 linhas, e até 3 hashtags.
- Depois disso o vídeo entra na [fila de publicação](08-publicacao-e-seguranca.md#fila-que-não-publica-duas-vezes).

## Comandos que ajudam

Testados em 27/12/2026 com o FFmpeg 9, em um vídeo de teste. Troque os nomes dos arquivos pelos seus.

**Montar um rascunho com imagens paradas e a voz.** Bom para conferir o ritmo antes de animar. O arquivo `lista.txt` diz qual imagem aparece e por quantos segundos. A última imagem se repete no fim, sem duração:

```text
file 'plano01.png'
duration 2.5
file 'plano02.png'
duration 1.8
file 'plano02.png'
```

```bash
ffmpeg -f concat -safe 0 -i lista.txt -i voz.wav \
  -vf "scale=1080:1920,fps=30,format=yuv420p" \
  -c:v libx264 -c:a aac -shortest rascunho.mp4
```

**Achar silêncio maior que 0,6 segundo na voz:**

```bash
ffmpeg -hide_banner -nostats -i voz.wav -af silencedetect=noise=-35dB:d=0.6 -f null -
```

**Achar tela parada por mais de 1,5 segundo:**

```bash
ffmpeg -hide_banner -nostats -i rascunho.mp4 -vf freezedetect=n=-60dB:d=1.5 -map 0:v -f null -
```

**Deixar o volume em -14 LUFS:**

```bash
ffmpeg -i rascunho.mp4 -c:v copy -af loudnorm=I=-14:TP=-1:LRA=11 -ar 48000 -c:a aac -b:a 192k final.mp4
```

**Medir o volume final:**

```bash
ffmpeg -hide_banner -nostats -i final.mp4 -af ebur128=peak=true -f null -
```

**Gerar a folha com 12 imagens.** Troque `60` pela duração do vídeo em segundos:

```bash
ffmpeg -i final.mp4 -vf "fps=12/60,scale=270:-1,tile=4x3" -frames:v 1 folha.png
```

## Exercício

Faça um rascunho feio: a voz do seu roteiro, uma imagem parada por frase e o primeiro comando. Assista sem som. Se você não entende a história só pelas imagens, o problema está na lista de planos.

## Pronto quando

- [ ] O rascunho conta a história sem som.
- [ ] Os comandos de silêncio e tela parada não acusam nada fora da virada.
- [ ] O volume medido ficou perto de -14 LUFS.
- [ ] A lista de conferência passou inteira.

---

**Anterior:** [Aula 6. Imagem e som](06-imagem-e-som.md) · **Próxima:** [Aula 8. Publicação e segurança](08-publicacao-e-seguranca.md)
