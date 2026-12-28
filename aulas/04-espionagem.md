# Aula 4. Espionagem do nicho

[← Aula 3](03-pesquisa-profunda.md) · [Início do curso](../README.md) · [Aula 5 →](05-roteiros.md)

**Módulo:** Pesquisar · **Leitura:** 10 min

"Espionagem" aqui é olhar com método o que já é público. Ninguém invade nada, ninguém copia vídeo. O objetivo é descobrir **por que** um vídeo funcionou e transformar isso em um teste com história própria.

**Nesta aula você vai:**

- escolher canais para acompanhar
- comparar vídeos de forma justa
- usar o método em outro nicho, sem copiar ninguém

**Você precisa de:** uma planilha. O script de coleta é opcional.

A diferença para a [Aula 3](03-pesquisa-profunda.md): a pesquisa profunda responde uma pergunta grande de vez em quando. A espionagem é a rotina que roda toda semana.

```mermaid
flowchart LR
    A[Escolher canais] --> B[Anotar números todo dia]
    B --> C[Achar o vídeo fora da curva]
    C --> D[Assistir e preencher a ficha]
    D --> E[Escrever uma hipótese]
    E --> F[Testar com história própria]
    F --> B
```

## 1. Escolher os canais

Acompanhamos 75 canais, 25 por idioma. Para começar, 10 bastam.

- **Mesmo público e mesmo tipo de vídeo.** Canal de história contra canal de história.
- **Tamanhos misturados.** Canal pequeno que estoura ensina mais do que canal gigante, porque o sucesso não veio da fama.
- **Canais novos.** Mostram o que funciona agora. No nosso estudo, cerca de um terço dos canais fortes tinha menos de 90 dias.
- **Ativos.** Pelo menos um vídeo nas últimas duas semanas.
- **Fora da lista:** canal que só repassa vídeo dos outros.

Uma vez por semana, procure canais novos com meia dúzia de buscas e troque os que pararam.

## 2. O que anotar por dia

Sempre no mesmo horário, com a hora escrita.

| Anote | Para quê |
| --- | --- |
| Data e hora da leitura | Sem isso o número não serve para comparar |
| Views, curtidas e comentários | O básico |
| Data e hora da publicação | Calcular o tempo no ar |
| Duração | Ver o tamanho que aparece entre os fortes |
| Título | Ver a promessa |
| Primeira frase falada | Ver o gancho |
| Visual | Papel, desenho plano, blocos 3D, pessoa |

## 3. Como comparar

Um milhão de views pode ser fracasso em um canal e milagre em outro. Compare cada vídeo **com o próprio canal dele**.

| Conta | Como fazer | O que mostra |
| --- | --- | --- |
| Views por hora | Views divididas pelas horas no ar | Quem está subindo agora |
| Ganho do dia | Views de hoje menos views de ontem | Quem continua vivo |
| Vezes a mediana | Views do vídeo divididas pela mediana do canal | O vídeo fora da curva |

Regras que evitam engano:

- Calcule a mediana só com vídeos de 48 horas ou mais.
- Chame de fora da curva o que passar de 3 vezes a mediana e tiver pelo menos 20 mil views.
- No máximo 2 vídeos por canal na lista do dia, senão um canal só toma tudo.
- Vídeo agendado pode contar idade desde o envio. Confira a data em que ficou público.

**Exemplo com números inventados.** O canal X tem sete vídeos com 48 horas ou mais: 4, 5, 6, 8, 9, 12 e 90 mil views. A mediana é 8 mil. O vídeo de 90 mil fez 11 vezes a mediana: vale estudar. No canal Y, a mediana é 200 mil e o vídeo novo fez 210 mil: é um dia normal, mesmo com mais que o dobro das views.

> **Atenção à regra da API.** Por padrão, a política de desenvolvedores do YouTube não deixa um programa criar métricas novas com os dados da API, nem juntar dados de canais de donos diferentes (seções III.E.2 e III.E.4). Por isso o script deste curso só guarda os números como o YouTube entrega, um arquivo por canal, e não faz essas contas. Na nossa leitura, o caminho mais simples é anotar à mão, na [ficha](../modelos/ficha-de-video-estudado.md), os números que aparecem na página pública do vídeo e fazer a conta ali.
>
> **Para automatizar, existe uma exceção oficial.** Quem aceita um termo extra e tem o uso aprovado pelo YouTube pode criar notas e proporções próprias, comparar canais diferentes e guardar views, curtidas, inscritos e quantidade de comentários por até 36 meses. Títulos, nomes e textos continuam no limite de 30 dias, e a métrica precisa aparecer como sua, não do YouTube. O pedido é feito no [formulário oficial](https://support.google.com/youtube/contact/yt_api_form): escolha "Section 5: Use Cases, API Integration, and Feature Implementation" e depois "Analytics & Reporting". A página não cita "vezes a mediana" nem "views por hora" pelo nome, então descreva no pedido as contas que você quer fazer.
>
> Fontes, consultadas em 27/12/2026: [política de desenvolvedores](https://developers.google.com/youtube/terms/developer-policies) e [regras para métricas próprias](https://developers.google.com/youtube/terms/derived-metrics-policy).

## 4. Assistir antes de explicar

O título não conta o motivo. Antes de escrever "funcionou por causa de X":

1. Assista até o fim, no mudo, no máximo 3 vídeos por dia.
2. Leia a legenda.
3. Preencha a ficha: regra, exemplos, virada, última fala, cortes e o que aparece a cada frase.
4. Escreva o que você viu e, separado, o que você acha.

A aba de inspiração do YouTube Studio também mostra o que o público do seu canal procura. Vale uma olhada por semana, canal por canal.

## 5. Transformar em teste

O resultado da leitura do dia são só três coisas:

- **Três lições**, com o vídeo que mostra cada uma.
- **Três ideias próprias**, que passem na [ficha de originalidade](05-roteiros.md#passo-1-escolha-a-ideia).
- **Uma mudança** no próximo roteiro.

A mudança vira hipótese com critério no [plano de teste](../modelos/plano-de-teste.md). Um exemplo:

> Vi: vídeos fortes mostram três exemplos em menos de 15 segundos.
> Acho: exemplo rápido segura quem ia passar.
> Testo: 4 histórias com três exemplos em 15 segundos contra 4 com um exemplo longo, no mesmo canal.
> Decido: 30% de diferença na mediana de continuaram assistindo, depois de 48 horas.

## O que os nossos estudos encontraram

Foram dois: o de 23/12/2026, com 85 canais de histórias em português, e o de 27/12/2026, com vídeos de regra em português, inglês e espanhol.

> **Publicamos os padrões, não as tabelas.** A política de desenvolvedores do YouTube limita juntar e republicar números de canais de donos diferentes. Por isso, aqui vai o que aprendemos em palavras. Números com casa decimal, só os dos nossos canais.

### O que os canais fortes fazem

Do sinal mais forte para o mais fraco:

1. **Contam uma história inteira**, não uma cena solta.
2. **O que é falado aparece na tela na mesma hora.**
3. **Falam rápido e com coisa concreta:** perto de 200 palavras por minuto em português, com nome, número e objeto.
4. **O começo promete e o final paga.**
5. **Repetem um formato.** Nos fortes, as views se espalham por muitos vídeos. Nos fracos, um vídeo só carrega o canal.
6. **Publicam menos do que se imagina:** perto de um por dia. Postar mais quase não mudou o resultado de cada vídeo.
7. **O título pesa pouco.**

### Que tipo de regra vai bem

| Tipo de regra | O que vimos | Confiança |
| --- | --- | --- |
| "Todo mundo tem ou faz isso, menos eu" | O tipo mais forte em português. Fraco em inglês e espanhol, e puxado por poucos canais | Média |
| Poder que qualquer um pode ganhar por um objeto ou jogo simples | Foi bem nos três idiomas quando o critério é concreto e tem consequência | A mais alta que temos |
| Poder abstrato ou com lição de moral | Foi mal nos três | Média |
| Só funciona quando a casa inteira cumpre uma condição | Foi bem em português, com poucos exemplos. Versão de terror foi mal | Baixa |
| Esperar alguém da família, sem ameaça nem segredo | Foi mal em inglês e espanhol | Média |
| Regra que revela o que a pessoa esconde | Forte em inglês | Média |
| Objeto da casa que conta a própria história | Forte em espanhol | Média |

**Ter regra não basta.** Com ou sem regra, o vídeo típico fica parecido. Dentro de um mesmo tipo, a diferença entre o melhor e o pior é enorme. O jeito de contar pesa mais que o tipo.

### Temas já batidos

Vimos tantas vezes que evitamos: mentira que muda o corpo ou vira verdade, flor, número ou palavra em cima da cabeça, animal que fala uma vez só, limite de palavras por dia, fofoca que vira bicho, chuva de comida, proibido rir ou chorar, desenho que ganha vida, troca de corpo, lugar das coisas perdidas, linha que divide a rua, data da morte, sombra que age sozinha, chão de lava, tristeza que faz chover, gente que encolhe e casa que anda.

### O que muda por idioma

| | Português | Inglês | Espanhol |
| --- | --- | --- | --- |
| Fala comum entre os fortes | 175 a 215 palavras por minuto | 200 a 265 | 155 a 180 |
| Abertura comum | Regra de um lugar | Regra da cidade com castigo | "Você" como personagem |
| Final comum | Uma imagem que fecha | Pergunta pessoal e um pedido | Pergunta ou volta ao início |

A nossa versão em espanhol fala perto de 200 palavras por minuto. É rápido para o que vimos lá, então os próximos roteiros em espanhol terão perto de 15% menos palavras.

**Limites:** o primeiro estudo olhou mais quem deu certo. Receita e retenção dos outros não são públicas. Padrão mostra o que os fortes têm em comum, não prova a causa.

## Coleta com a API oficial

O script [`scripts/coletar.py`](../scripts/coletar.py) lê os números públicos dos vídeos recentes de cada canal da sua lista. Ele usa só o Python 3.9 ou mais novo, sem instalar nada a mais.

**1. Pegue uma chave.** No Google Cloud, crie um projeto, ative a YouTube Data API v3 e gere uma chave de API. O passo a passo é o da [documentação oficial](https://developers.google.com/youtube/v3/getting-started).

**2. Guarde a chave fora dos arquivos.** Ela entra por variável de ambiente, um valor que só o seu terminal conhece. No macOS ou Linux:

```bash
read -rs YOUTUBE_API_KEY && export YOUTUBE_API_KEY
```

Cole a chave e aperte Enter. Ela não aparece na tela nem fica no histórico.

**3. Monte a lista.** Copie `scripts/canais.exemplo.csv` para `canais.csv` e troque pelos canais que você escolheu. O código do canal começa com `UC`.

**4. Rode.**

```bash
python3 scripts/coletar.py --channels canais.csv --out dados
```

Sai um arquivo por canal e por leitura dentro de `dados/`, com título, publicação, duração, views, curtidas e comentários.

- **Leituras com mais de 30 dias são apagadas** da pasta de saída, porque, sem a permissão extra citada acima, a política do YouTube não deixa guardar esses números por mais tempo. Para ver antes o que sairia, use `--dry-run`.
- **As pastas `dados/` e a lista `canais.csv` ficam fora do Git**, para ninguém publicar os canais que acompanha sem querer.
- **A API não diz se um vídeo é Short.** O script usa a duração de até 180 segundos, então um vídeo horizontal curto também entra.
- **Custo:** ler canais, listas e vídeos custa 1 unidade por pedido, de 10.000 grátis por dia. Dez canais gastam perto de 21. Fonte: [tabela oficial de cotas](https://developers.google.com/youtube/v3/determine_quota_cost), consultada em 27/12/2026.

## Limites

- Nunca curta, comente, siga ou assista em sequência para parecer público. É ação artificial e pode custar a conta.
- Nada de baixar, recortar ou reenviar vídeo de terceiros.
- Não copie frase, personagem, título ou sequência de cenas. O que se aproveita é a estrutura.
- Não raspe páginas do YouTube com robô. A política da API proíbe.
- Não publique a lista de quem você estuda.

## O mesmo método em outro nicho

O método não depende de histórias. Troque as peças:

| Peça | Histórias | Receitas | Consertos em casa | Notícia de um tema |
| --- | --- | --- | --- | --- |
| O que é o gancho | A regra absurda | O prato pronto | O defeito aparecendo | O fato mais estranho |
| O que comparar | Views em 48 h | Salvamentos e views | Views em 30 dias | Views nas primeiras 24 h |
| O que olhar na tela | A fala vira imagem | O passo aparece na mão | O antes e o depois | A prova do que se diz |
| Risco principal | Parecer molde | Copiar receita de alguém | Ensinar algo perigoso | Publicar sem conferir |

Passos para adaptar:

1. Diga em uma frase **o que a pessoa ganha** ao assistir.
2. Escolha 10 canais que entregam isso, de tamanhos diferentes.
3. Anote por 14 dias, sem mudar nada no seu canal.
4. Separe os vídeos fora da curva e preencha a ficha de cada um.
5. Procure o que **três ou mais canais diferentes** têm em comum. Se só um faz, pode ser a fama dele.
6. Teste uma coisa por vez, com o critério escrito antes.

A coluna de receitas, consertos e notícias é um exemplo de adaptação. Só testamos o método em canais de histórias.

## Exercício

Escolha 5 canais do seu nicho e preencha a [ficha](../modelos/ficha-de-video-estudado.md) de 3 vídeos: um que foi muito acima do normal do canal, um normal e um que foi mal. Escreva uma hipótese que os três não contradigam.

## Pronto quando

- [ ] A sua lista tem 10 canais ativos, de tamanhos diferentes.
- [ ] Cada ficha separa o que você viu do que você acha.
- [ ] Você tem três lições, três ideias próprias e uma mudança para testar.

---

**Anterior:** [Aula 3. Pesquisa profunda](03-pesquisa-profunda.md) · **Próxima:** [Aula 5. Da ideia ao roteiro](05-roteiros.md)
