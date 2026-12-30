# Aula 10. Testes

[← Aula 9](09-autenticidade-e-monetizacao.md) · [Início do curso](../README.md) · [Aula 11 →](11-acertos-e-erros.md)

**Módulo:** Medir e melhorar · **Leitura:** 7 min

Teste é a parte que transforma palpite em decisão. Aqui estão as nossas regras, o que está rodando agora e o que já foi decidido.

**Nesta aula você vai:**

- comparar duas opções com critério escrito antes
- ver o que estamos testando agora
- saber quando não concluir

**Você precisa de:** o [plano de teste](../modelos/plano-de-teste.md).

## Regras que valem para todo teste

1. **Escreva o critério antes.** Decidir depois de ver o número é escolher a resposta que agrada.
2. **Compare dentro do mesmo canal.** Português contra português, espanhol contra espanhol.
3. **Só entram vídeos com 48 horas ou mais no ar.**
4. **Compare medianas, não o melhor vídeo.** Um sucesso isolado esconde nove fracos.
5. **Mínimo de 4 vídeos de cada lado** e diferença de pelo menos 30%. Menos que isso é empate: mais uma semana.
6. **Uma mudança por vez.** O que mudar junto fica anotado em cada vídeo.
7. **Data especial é pista.** Natal e Ano-Novo mudam o hábito das pessoas.

Os números 4 e 30% são escolha nossa, não regra de plataforma. O [plano de teste em branco](../modelos/plano-de-teste.md) já traz esses campos.

## Em andamento

Situação em 27/12/2026.

### Dois vídeos por dia

| Item | Detalhe |
| --- | --- |
| Período | 25/12/2026 a 07/01/2027 |
| Leituras | 31/12/2026 e 07/01/2027 |
| Hipótese | Dois vídeos completos por dia rendem mais por vídeo do que o ritmo antigo, de vários curtos |
| Medida | Mediana de views em 48 horas, continuaram assistindo, percentual assistido, segundos por view e inscritos |
| Decisão | Diferença de 30% ou mais na mediana, com 4 vídeos ou mais de cada lado |
| Limite conhecido | Ritmo e formato mudaram juntos. Este teste não separa os dois. O teste limpo de ritmo vem depois: uma semana com 1 por dia, outra com 2 por dia |

### Curta contra longa

| Item | Detalhe |
| --- | --- |
| Período | O mesmo do teste acima |
| Hipótese | Curtas (45 a 65 s) e longas (80 a 105 s) têm resultados diferentes no mesmo canal |
| Medida | Views em 48 horas e segundos por view |
| Decisão | Mesma regra de 30% e 4 vídeos |
| Parcial | Um sucesso de cada lado. Sem decisão |

### Manhã contra noite

| Item | Detalhe |
| --- | --- |
| Período | O mesmo |
| Como | Uma vaga de manhã e outra à noite. Curta e longa trocam de lugar todo dia, para o tamanho não se confundir com o horário |
| Hipótese | Um dos horários rende mais em cada idioma |
| Decisão | Mesma regra |
| Parcial | Em português, um sucesso de manhã e outro à noite. Em espanhol, o vídeo de 26/12 ao meio-dia estourou e o de 27/12, também ao meio-dia, estava em 0 depois de quase 8 horas. Sem decisão |

### Papel contra blocos em 3D

| Item | Detalhe |
| --- | --- |
| Início | 27/12/2026, com um piloto em português |
| Hipótese | O visual em 3D, comum entre os vídeos fortes do nicho, ajuda a segurar o gancho |
| Medida | Continuaram assistindo e views em 48 horas |
| Decisão | Um piloto só não decide. É preciso chegar a 4 vídeos de cada lado |
| Parcial | 990 views com 11 horas. Sem decisão |

### Título com a regra ou com situação

| Item | Detalhe |
| --- | --- |
| Início | 24/12/2026 |
| Hipótese | Título que abre com a regra do lugar rende mais |
| Medida | Views em 48 horas, no mesmo canal |
| Pista anterior | No estudo de canais, o título pesou pouco |
| Parcial | Poucos vídeos. Sem decisão |

## O próximo teste: os traços das campeãs

Escrito em 27/12/2026, antes de produzir. São **seis roteiros novos**, três curtos e três longos, com os cinco traços que só as duas campeãs tinham:

1. Pergunta curta logo depois da regra, com resposta na hora.
2. Alguém briga com a regra, piora a cada tentativa e perde antes da virada.
3. O adulto é a piada. Sem saudade.
4. O que está em jogo é pequeno e prático.
5. O final desfaz o ganho com ironia, sem moral e sem pergunta.

A medida é "continuaram assistindo", lida no painel **24 horas** depois de cada estreia. As views esperam as 48 horas de sempre.

| Continuaram assistindo | O que vamos fazer |
| --- | --- |
| 75% ou mais | O padrão ganha força. Repetir a montagem com outra regra |
| De 65% a 75% | Trocar só a abertura no próximo |
| Abaixo de 65% | A montagem não basta. Comparar a primeira frase e o primeiro quadro com os das campeãs |
| 0% de views do feed | O vídeo não foi testado. Fica em linha separada e não entra na conta |

Cuidados que já deixamos escritos:

- O corte de 75% é inferência nossa, tirada de 9 leituras.
- Os cinco traços entram juntos. Se der certo, saberemos que o **conjunto** ajuda, não qual deles.
- As seis devem sair com a voz gratuita. A voz fica anotada em cada vídeo, porque também pode pesar.
- Duas histórias de "quem faz isso manda em todos" nunca saem em seguida, para o canal não virar molde.
- Na leitura do nicho, anotamos também os vídeos que subiram **sem** esses traços.

## Hipóteses separadas

Para testar depois, uma de cada vez. A regra de decisão é a mesma: medianas, 4 vídeos de cada lado, 30% de diferença. Para medidas em porcentagem, a sugestão deste curso é exigir 10 pontos ou mais. Esse limite ainda não foi usado por nós.

| Hipótese | O que muda | Medida que decide | Por que pode falhar |
| --- | --- | --- | --- |
| Pergunta curta com resposta entre 4 e 6 s segura mais | Só os segundos 4 a 6 | Continuaram assistindo | O mesmo roteiro com pergunta parou perto de 2 mil views em espanhol, com 70,6% (atualizado em 29/12) |
| Comédia de teimosia puxa mais que saudade | O tom, com o mesmo tamanho | Continuaram assistindo e views em 48 h | As duas campeãs saíram no mesmo dia |
| Regra desenhada no primeiro quadro segura mais | O primeiro plano. Entra em todos os vídeos novos, então só dá para comparar com os anteriores | Continuaram assistindo | O piloto 3D já fazia isso e não andou |
| Espanhol mais devagar segura mais | 15% menos palavras | Percentual assistido | A história D foi bem em espanhol falando rápido |
| "Continuaram assistindo" acima de 75% anuncia quem vai andar | Nada. É só leitura | Views em 48 h dos próximos vídeos | Só 9 leituras até agora |

## Já feitos

| Teste | Quando | Hipótese | O que saiu | Decisão |
| --- | --- | --- | --- | --- |
| Volume alto de vídeos de 12 a 25 s | 13/12 a 23/12/2026 | Muitos vídeos por dia encontrariam um campeão | Mediana de 1.159 views em 7 dias. 44,7% continuaram assistindo e 15 segundos por view | Formato parado em 24/12 |
| Mesma história em três idiomas | Desde 24/12/2026 | Uma história boa funciona em qualquer idioma | Uma funcionou em português e espanhol. Outra só em português. Nenhuma em inglês até agora | Hipótese fraca. Continua por custo baixo, com leitura separada por canal |
| Voz gratuita no lugar da paga | 24/12/2026 | Dá para manter a clareza sem pagar por crédito | Reconhecimento de fala entendeu 100% das palavras. Efeito na audiência: sem leitura | Reserva aprovada. Voz paga enquanto o crédito cobre a história inteira; senão, tudo com a gratuita. Cada vídeo leva a marca de qual voz usou. **30/12:** deixou de ser reserva automática ([por quê](../descobertas.md#correção-entender-a-voz-não-é-gostar-da-voz)) |
| Reels em rajada por programa | 20/12/2026 | Publicar tudo de uma vez economizaria tempo | Conta suspensa em seguida, devolvida em 23/12 | Nunca mais. Veja [Publicação](08-publicacao-e-seguranca.md) |

O teste de volume não foi um experimento controlado: era a operação normal daquele período, lida depois.

## Na fila

- Ritmo limpo: uma semana com 1 vídeo por dia, outra com 2, mesmo formato.
- Criança que age contra narrador que observa.
- Descobrir o que trava o canal em inglês antes de produzir mais para ele.

## Metas que usamos para saber se um vídeo foi bem

São referências nossas, tiradas da própria base e do estudo de canais. Não são regra do YouTube.

| Medida em 7 dias | Base do formato antigo | Meta |
| --- | ---: | ---: |
| Continuaram assistindo | 44,7% | 55% ou mais. Na leitura de 27/12, quem estourou passou de 76% |
| Percentual assistido | 83,6% em vídeos de 16 a 25 s | 65% ou mais em histórias longas |
| Segundos por view | 15 | 55 ou mais em histórias longas |
| Curtidas por mil views | 11,2 | 20 ou mais |
| Comentários por mil views | 0,22 | 0,35 ou mais |
| Views | 1.159 | 2.400 ou mais |

Leia os 5 primeiros vídeos juntos. Se o gancho falhar em 4 deles, reescreva os 3 primeiros segundos antes de mexer no resto.

## Exercício

Escolha uma hipótese da tabela, ou uma sua, e preencha o [plano de teste](../modelos/plano-de-teste.md) inteiro **antes** de escrever os roteiros. Peça para alguém ler e responder: "o que você vai fazer se der empate?".

## Pronto quando

- [ ] O critério está escrito com número, data e canal.
- [ ] Só uma coisa muda entre os dois lados.
- [ ] Você sabe o que fará em cada resultado, inclusive no empate.

---

**Anterior:** [Aula 9. Autenticidade e monetização](09-autenticidade-e-monetizacao.md) · **Próxima:** [Aula 11. Acertos e erros](11-acertos-e-erros.md)
