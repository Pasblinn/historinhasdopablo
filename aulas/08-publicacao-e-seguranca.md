# Aula 8. Publicação e segurança

[← Aula 7](07-producao.md) · [Início do curso](../README.md) · [Aula 9 →](09-autenticidade-e-monetizacao.md)

**Módulo:** Publicar · **Leitura:** 4 min

Perder a conta custa mais que perder um vídeo. Esta parte junta o que aprendemos, principalmente com uma suspensão.

**Nesta aula você vai:**

- publicar em um ritmo que não assusta a plataforma
- montar uma fila que não repete vídeo
- saber o que fazer se a conta for suspensa

**Você precisa de:** a conta criada, com verificação em duas etapas.

## O que aconteceu no Instagram

**Fatos**

- Em 20/12/2026, um programa publicou **9 Reels entre 14:22 e 14:29**, perto de um a cada 45 segundos.
- As tentativas seguintes falharam.
- Por volta de 1:00 do dia 21/12, a conta mostrou a tela de suspensão, pedindo confirmação de que éramos humanos.
- A apelação foi enviada no mesmo dia, às 17:05.
- A conta voltou em 23/12, e um Reel de teste entrou normalmente.

**A nossa leitura, que não é fato:** a rajada causou a suspensão. A plataforma não informou o motivo. O que a regra pública diz é que publicar "em frequência muito alta", à mão ou por programa, pode ser tratado como spam, sem dizer um número. Fonte: [política de spam da Meta](https://transparency.meta.com/policies/community-standards/spam/), consultada em 27/12/2026.

**O que mudou depois**

- No máximo 2 Reels por dia.
- Pelo menos 3 horas entre eles.
- Um por vez, nunca uma fila de uma vez.
- Deu erro: esperar 3 horas. Deu erro de novo: parar e uma pessoa olha.

## Ritmo que usamos

| Plataforma | Nosso ritmo | O que a página oficial diz | O que observamos |
| --- | --- | --- | --- |
| YouTube Shorts | 2 por dia por canal, com horas de distância | Existe limite de envios em 24 horas, somando computador, celular e API. O número não é publicado e muda por país e histórico. [Fonte](https://support.google.com/youtube/answer/10383400) | Teto de 10 envios em 24 horas por canal |
| Instagram Reels | Até 2 por dia, 3 horas entre eles | As páginas divergem: [uma](https://developers.facebook.com/docs/instagram-platform/content-publishing/) fala em 100 posts por API em 24 horas, [outra](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/content_publishing_limit/) em 50 | Suspensão depois de 9 em 6 minutos |
| TikTok | sem ritmo definido | sem leitura | sem leitura |

Consultas de 27/12/2026. **O limite técnico não é um ritmo seguro.** A nossa conta foi suspensa muito abaixo de 50 posts.

### Conta nova

Prática comum entre agências, que não é regra oficial e que nós não medimos: alguns dias sem publicar, depois 1 por dia, depois 2 ou 3. Subir devagar custa pouco perto de perder a conta.

## Grade

Exemplo da nossa, em horário de Brasília. **Não provamos que estes horários são melhores.** Em português, um sucesso saiu de manhã e outro à noite.

| Canal | Manhã | Noite |
| --- | --- | --- |
| Português | 09:00 | 20:00 |
| Inglês | 11:00 | 20:00 |
| Espanhol | 12:00 | 21:00 |

Curta e longa trocam de lugar a cada dia.

## Idioma

- **Um idioma por canal**, em tudo: voz, legenda, título, descrição, texto na tela e página "Sobre".
- Ajuste o idioma do vídeo e do canal nas configurações.
- Se um vídeo saiu no idioma errado, corrija o próximo. Os nossos antigos continuam no ar: decidimos não esconder.
- Um arquivo próprio por canal. Nunca o mesmo arquivo em dois.

## Fila que não publica duas vezes

Se você automatizar, cada vídeo precisa ter um estado só:

```mermaid
stateDiagram-v2
    [*] --> Rascunho
    Rascunho --> Aprovado: uma pessoa aprovou
    Aprovado --> Publicando: vaga reservada
    Publicando --> Publicado: link conferido
    Publicando --> Falhou: erro
    Falhou --> Aprovado: conferido que não está no canal
    Publicado --> [*]
```

1. **Sem aprovação, não publica.**
2. **Reserve antes de enviar**, para dois programas não mandarem o mesmo vídeo.
3. **Antes de tentar de novo, olhe o canal.** O envio pode ter dado certo mesmo com erro na tela.
4. **Espere cada vez mais entre tentativas**, por exemplo 5, 15 e 60 minutos. No Instagram, 3 horas.
5. **Limite atingido:** pare por 24 horas.
6. **Vaga vazia fica vazia.** Avise alguém e siga.

## Segurança da conta

- Verificação em duas etapas ligada. O programa de parceiros do YouTube exige.
- Senhas e chaves em um cofre de senhas, nunca em arquivo, planilha ou conversa.
- Só ferramentas oficiais da plataforma para publicar.
- E-mail de recuperação e telefone em dia, com acesso de mais de uma pessoa de confiança.
- Nada de comprar views, inscritos ou curtidas.

## Se a conta for suspensa

1. Pare tudo que publica sozinho.
2. Tire prints da tela e anote data e hora.
3. Use a apelação que a própria tela oferece, uma vez, com calma e a verdade.
4. **Não crie outra conta para fugir da suspensão.** Pode piorar.
5. Quando voltar, publique um vídeo, espere um dia e retome devagar.

O prazo oficial de apelação do Instagram: sem leitura, porque a página não abriu na nossa consulta.

## Exercício

Escreva em uma folha: quantos vídeos por dia você vai publicar em cada plataforma, o intervalo entre eles, o que faz no primeiro erro e o que faz no segundo.

## Pronto quando

- [ ] As contas têm verificação em duas etapas e senha em cofre.
- [ ] A folha de ritmo está escrita antes do primeiro vídeo.
- [ ] Você sabe conferir se um envio que deu erro entrou mesmo assim.

---

**Anterior:** [Aula 7. Produção](07-producao.md) · **Próxima:** [Aula 9. Autenticidade e monetização](09-autenticidade-e-monetizacao.md)
