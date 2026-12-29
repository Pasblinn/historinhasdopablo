# Aula 3. Pesquisa profunda

[← Aula 2](02-resultados.md) · [Início do curso](../README.md) · [Aula 4 →](04-espionagem.md)

**Módulo:** Pesquisar · **Leitura:** 5 min

Pesquisa profunda é responder **uma** pergunta por vários caminhos independentes e depois procurar onde eles discordam. Foi isso que tirou os canais do formato antigo.

**Nesta aula você vai:**

- fazer a sua própria pesquisa em 9 passos
- montar uma tabela de traços
- não cair em coincidência

**Você precisa de:** 6 vídeos do mesmo canal, 2 bons e 4 ruins.

Dá para fazer à mão ou com ajuda de ferramentas de IA que leem e organizam. Nós usamos as ferramentas, com cada frente rodando ao mesmo tempo: a segunda pesquisa voltou em menos de 20 minutos. À mão o método é igual e leva mais tempo.

```mermaid
flowchart TD
    A[Uma pergunta] --> B[Duas perguntas de controle]
    B --> C1[Frente 1: roteiros]
    B --> C2[Frente 2: imagem e som]
    B --> C3[Frente 3: meus números]
    B --> C4[Frente 4: nicho]
    C1 --> D[Tabela de traços]
    C2 --> D
    C3 --> D
    C4 --> D
    D --> E{A explicação passa nas perguntas de controle?}
    E -- Não --> F[É palpite. Anote e siga]
    E -- Sim --> G[É hipótese. Vira teste]
```

## Passo 1. Escreva uma pergunta só

Ruim: "como crescer no YouTube?". Boa: "por que estas duas histórias passaram de 25 mil views e estas quatro não passaram de 2 mil?".

A pergunta boa cita **vídeos concretos**, separa quem foi bem de quem foi mal e tem resposta que se confere.

## Passo 2. Escolha as perguntas de controle

São os casos que derrubam explicação fácil. Procure:

- Um vídeo que fez tudo certo e mesmo assim foi mal.
- O mesmo vídeo com resultado diferente em outro canal.

Se a sua explicação não dá conta desses casos, ela é palpite.

## Passo 3. Separe em frentes

Cada frente tem uma pergunta, uma fonte e uma entrega. Uma não vê a resposta da outra até o fim, para não copiar a conclusão.

| Frente | Pergunta | Fonte | Entrega |
| --- | --- | --- | --- |
| Roteiros | O que os fortes têm no texto que os fracos não têm? | Texto de cada vídeo com o segundo de cada fala | Tabela de traços |
| Imagem e som | A tela ou a trilha explicam? | Imagens paradas do vídeo, cortes contados, volume medido | Tabela de medidas |
| Meus números | Quando separou, e em qual medida? | Painel do canal, com hora da leitura | Curva por hora e retenção |
| Nicho no meu idioma | Quem tentou a mesma ideia foi bem ou mal? | Páginas públicas dos vídeos | Padrões em palavras |
| Nicho em outro idioma | O padrão se repete fora? | Igual | Padrões e contradições |

Para imagem, estas medidas bastam: uma imagem a cada meio segundo nos 3 primeiros segundos e uma a cada 2 segundos no resto. Os comandos estão na [Aula 7](07-producao.md#comandos-que-ajudam).

## Passo 4. Inclua quem falhou com a mesma ideia

Olhar só os campeões engana. Quase todo campeão tem gancho, corte rápido e título curioso. Muitos fracassos também têm. **Só o que falta nos fracassos merece atenção.**

A nossa primeira pesquisa olhou mais os que deram certo. A segunda corrigiu isso.

## Passo 5. Marque cada frase

| Marca | Quer dizer |
| --- | --- |
| **Fato** | Medi ou li em página oficial, com data |
| **Hipótese** | Combina com os dados e dá para testar |
| **Palpite** | Parece, mas não tenho dado |
| **Sem leitura** | Não medi |

Toda frente termina com uma lista obrigatória: **"o que contradiz a minha conclusão"**. Lista vazia é sinal de pesquisa rasa.

## Passo 6. Monte a tabela de traços

Vídeos nas colunas, traços nas linhas, sim ou não em cada quadro. Use o [modelo em branco](../modelos/tabela-de-tracos.md).

Um pedaço da nossa:

| Traço | E | D | B | C | F | A | Leitura |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Estourou em português | sim | sim | não | não | não | não | |
| Pergunta curta com resposta entre 4 e 6 s | sim | sim | não | não | não | não | Candidato |
| Comédia, sem saudade | sim | sim | não | não | não | não | Candidato |
| Regra na primeira frase | sim | sim | sim | sim | sim | sim | Está em todos: não explica |
| Fala perto de 200 palavras por minuto | sim | sim | sim | sim | sim | sim | Está em todos: não explica |
| Menos de 60 segundos | sim | não | sim | não | sim | não | Não separa |

### Cuidado com a coincidência

São 6 vídeos e 2 sucessos. Um traço que aparece em exatamente 2 vídeos tem **1 chance em 15** de cair justo nos dois sucessos, por sorte. Se você testar 25 traços assim, espere achar 1 ou 2 "segredos" que não querem dizer nada.

Aconteceu com a gente: as duas campeãs citam o mesmo horário logo no começo. Ninguém acredita que seja isso.

Por isso, anote **quantos traços você testou**, não só os que combinaram.

## Passo 7. Procure as contradições

Junte as frentes e compare. As nossas discordaram, e foi a parte mais útil:

| Uma frente disse | Outra disse | O que fizemos |
| --- | --- | --- |
| Roteiro da E tem os dois sinais das campeãs | Em espanhol, o mesmo roteiro parou em 6 views na leitura de 27/12 e perto de 2 mil na de 29/12 | Os sinais ficam como hipótese |
| Regra que depende da família inteira foi bem em português | Em inglês e espanhol, histórias de esperar alguém foram mal | Não fazer várias parecidas |
| Abertura com imagem impossível é comum no nicho | O nosso vídeo com a abertura mais forte parou em 990 views | Adotar por higiene, sem esperar milagre |

## Passo 8. Mude uma coisa e escreva o critério

A pesquisa termina em **uma** mudança no próximo roteiro, com critério no [plano de teste](../modelos/plano-de-teste.md). Relatório que não muda o próximo vídeo foi leitura, não pesquisa.

## Passo 9. Confira por amostra

Antes de acreditar, abra de novo três afirmações, as mais importantes, e confira na fonte. Se uma estiver errada, confira todas.

## O que deu errado nas nossas pesquisas

- **Culpa apressada.** Culpamos o horário da noite em espanhol por dois vídeos. Depois um do meio-dia também estava em zero.
- **Leitura cedo demais.** Quase tudo foi lido com menos de 48 horas.
- **Legendas bloqueadas.** O YouTube pediu para provar que não era robô. O certo é parar ali e ler a legenda na própria página, à mão. Não procure um jeito de contornar.
- **Muita mudança junta.** A primeira pesquisa mudou tudo de uma vez. Funcionou para sair do lugar e atrapalhou para entender o motivo.

## Exercício

Preencha o [modelo de pesquisa profunda](../modelos/pesquisa-profunda.md) com 6 vídeos: 2 que foram muito bem e 4 que foram mal, do mesmo canal. Faça só duas frentes, roteiros e números, e a tabela com 10 traços.

## Pronto quando

- [ ] A tabela mostra pelo menos um traço que está em todos e por isso não explica nada.
- [ ] Existe uma lista do que contradiz a sua conclusão.
- [ ] Você escolheu uma mudança só, com critério escrito.

---

**Anterior:** [Aula 2. Resultados](02-resultados.md) · **Próxima:** [Aula 4. Espionagem do nicho](04-espionagem.md)
