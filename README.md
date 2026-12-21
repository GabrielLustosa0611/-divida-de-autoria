# Dívida de Autoria

Mini projeto em dupla de Projeto 1 (CESAR School).
Autores: **Gabriel Augusto Nunes Lustosa Nogueira** e **Davi Machado de Araujo Barros**

Jogo de terminal sobre decisões de uso de IA em trabalhos acadêmicos. Os alunos propõem casos, o monitor aprova e a turma joga. A escolha transparente custa pontos na hora. O atalho não custa nada na hora, mas vira dívida de autoria, cobrada na defesa oral no fim da rodada.

- Vídeo: https://youtu.be/NbikYUSKS_g

## Como rodar

É preciso ter Python 3.8 ou mais novo. Não há nada para instalar além dele.

1. Baixe ou clone este repositório.
2. Abra o terminal na pasta do projeto.
3. Rode `py app.py` no Windows ou `python3 app.py` no Linux e no Mac.

Os casos ficam em `casos.json`, que já vem com três casos de exemplo aprovados. As partidas ficam em `jogadas.json`, criado na primeira jogada.

## Prints

![Propor caso](prints/propor.png)
![Aprovar caso](prints/aprovar.png)
![Listar casos](prints/listar.png)
![Editar caso](prints/editar.png)
![Excluir caso](prints/excluir.png)
![Jogar](prints/jogar.png)

---

# Etapas do projeto

## 1. Desk Research

**Objetivo:** descobrir se as regras sobre uso de IA chegam claras ao estudante universitário, e onde elas ficam registradas.

| Tipo | Fonte | O que mostra |
|---|---|---|
| Dados | ABMES e Educa Insights, *Inteligência Artificial na Educação Superior* (2024) | 71% dos 300 entrevistados, entre universitários e interessados em entrar na faculdade, usam IA com frequência nos estudos. Em 2023 eram 53%. |
| Produção acadêmica | Alves e Santos, *Orientar ou regular?* (preprint, SciELO, 2026) | Só cerca de 25% das 111 universidades federais e estaduais tinham documento oficial sobre IA generativa. Várias proíbem IA em avaliações sem autorização do docente, e a declaração de uso é exigência central nas normas. |
| Produção acadêmica | Paz, *Diretrizes para o uso de IA generativa no ensino superior* (Educitec, v. 12) | Compara documentos de quatro instituições. UFMG e UFBA recomendam que a ementa informe o que é permitido; no SENAI CIMATEC, cabe ao docente explicitar os limites no planejamento. |

**Conclusão:** o uso de IA já é comum, mas a regra nem sempre existe no nível da instituição e pode mudar de uma disciplina para outra. Sobra para o estudante descobrir e lembrar cada uma.

**Limites:** a pesquisa da ABMES é de 2024 e inclui pessoas que ainda não estavam na faculdade. O estudo de Alves e Santos trata só de universidades públicas e ainda é um preprint.

**Links**

- https://abmes.org.br/arquivos/pesquisas/ABMES_IA_NA_EDUCACAO_SUPERIOR.pdf
- https://fpabramo.org.br/estudo-revela-aumento-do-uso-de-ia-no-ensino-superior/ (notícia com os números de 2023 e 2024)
- https://preprints.scielo.org/index.php/scielo/preprint/download/16234/32510/33311
- https://doi.org/10.31417/educitec.v12.2747

## 2. Canvas do Problema

| Bloco | Conteúdo |
|---|---|
| **Tema** | Regras de IA por disciplina |
| **Problema** | 71% dos entrevistados pela ABMES usam IA com frequência nos estudos, mas só cerca de 25% das universidades públicas analisadas têm documento oficial sobre o tema. O estudante precisa descobrir a regra de cada disciplina e corre o risco de usar IA onde não pode ou de esquecer de declarar. |
| **Público-alvo** | Diretos: estudantes universitários que cursam várias disciplinas ao mesmo tempo. Indiretos: professores, que precisam avaliar trabalhos com uso não declarado, e monitores, que respondem a mesma dúvida várias vezes. |
| **Gambiarras** | Perguntar no grupo da turma, procurar a mensagem antiga do professor, reler o enunciado ou confiar na memória. |
| **Desafios** | Técnico: a informação está espalhada. Cultural: há vergonha de perguntar se pode usar IA. Institucional: nem toda instituição tem norma, e a regra pode mudar ao longo do semestre. |
| **Oportunidades** | Menos uso indevido por engano, mais declarações corretas e consulta rápida antes de começar um trabalho. |

**Minha experiência com o problema:** passei por isso no trabalho individual de Gestão de Pessoas, quando fiquei em dúvida se podia usar IA.

## 3. Máquina do Tempo

**Ponto de partida:** como estudantes universitários sabem o que podem fazer com IA em cada disciplina?

| Passado (contexto) | Presente (problema) | Futuro (mundo ideal) |
|---|---|---|
| Antes da IA generativa, as dúvidas eram sobre cópia e citação, com regras mais conhecidas. | A IA entrou na rotina, e a permissão depende da disciplina e até da atividade. | Antes de começar um trabalho, o estudante consulta a regra em segundos. |
| A orientação vinha no enunciado ou na fala do professor. | A regra fica espalhada entre aula, enunciado e mensagens. | Todas as regras ficam em um só lugar, no mesmo formato. |
| Bastava listar as referências no fim do trabalho. | É preciso lembrar também se o uso tem que ser declarado. | Declarar o uso de IA vira hábito, sem medo nem dúvida. |

## 4. Três ideias e Matriz Esforço x Impacto

**6-3-5 individual**

1. **Regras de IA por disciplina:** cadastro com o que cada disciplina permite e se é preciso declarar.
2. **Gerador de declaração de uso de IA:** a pessoa responde perguntas e recebe o texto da declaração pronto.
3. **Leitor automático de ementas:** o sistema lê o PDF da ementa e extrai a regra de IA sozinho.

| Ideia | Impacto | Esforço | Quadrante |
|---|---|---|---|
| 1. Regras por disciplina | Alto | Baixo | Quick Win (**escolhida**) |
| 2. Gerador de declaração | Baixo | Baixo | Tarefa complementar |
| 3. Leitor de ementas | Alto | Alto | Grande projeto |

**Por que a ideia 1:** resolve a dúvida que vem antes das outras ("posso usar?") e cabe no prazo. A ideia 2 só ajuda quem já sabe que precisa declarar. A ideia 3 exige leitura de PDF e falha quando a ementa não fala de IA.

**Depois da validação:** na etapa 5, a ideia 1 evoluiu de um cadastro de regras para um jogo de dilemas. O problema continua o mesmo; mudou a forma de resolver.

## 5. Don't Build This

**Texto da 1ª tentativa**

> Contexto: estudantes de graduação em tecnologia que cursam várias disciplinas no mesmo semestre.
> Problema: cada disciplina tem uma regra diferente sobre IA, e ela fica espalhada entre aula, enunciado e mensagens. O estudante pode usar IA onde não é permitido ou esquecer de declarar.
> Diferencial: blocos de notas e grupos de mensagens guardam a informação solta. Aqui toda regra tem o mesmo formato: uso permitido, parcial ou proibido, e se precisa declarar.
> Como funciona: um programa simples em que o estudante cadastra, lista, edita e exclui as regras das suas disciplinas. É um mini projeto acadêmico, de uso individual, sem objetivo comercial.

**Tentativas**

| Tentativa | Nota | O que mudou em relação à anterior |
|---|---|---|
| 1 | 24 | Texto original: cadastro de regras por disciplina. |
| 2 | 41 | Tema escrito no texto, dados da Desk Research, regra por atividade e "checar entrega" com declaração gerada. |
| 3 | 58 | Virou jogo de dilemas para treinar antes da entrega, sem gerar declaração pronta. |
| 4 | 71 | Trade-off com custo e risco, justificativa obrigatória e fim do cronômetro. |
| 5 | 78 | Sorteio trocado por dívida de autoria cobrada na defesa oral, casos propostos pelos alunos e resumo da turma. |
| 6 | **84** | Rubrica de três perguntas, avaliação cruzada, custo e dívida definidos pelo monitor e orçamento de energia da turma. |

![Nota final do Don't Build This](prints/dont-build-this.png)

**Maior risco apontado e como vou reduzir**

O Gem apontou como maior risco a fila única: se a turma inteira joga em sequência no computador do monitor, a aula acaba antes de todo mundo jogar, e o jogo vira um teatro de poucos voluntários. Para reduzir isso, na próxima versão cada dupla vai jogar no próprio computador, e no fim da aula um comando "Importar" vai juntar os arquivos `jogadas.json` das duplas no computador do monitor. Nesta prova de conceito, cada computador já guarda as próprias jogadas em JSON, o que facilita essa junção depois.

**Descrição final depois dos ajustes (nota 84)**

> Tema da disciplina: Letramento em IA, eixo Educação e Integridade Acadêmica. A disciplina pede uma prova de conceito em Python no formato CRUD, rodando no terminal.
>
> Contexto: estudantes dos primeiros períodos de cursos de tecnologia. Em pesquisa da ABMES (2024), 71% dos 300 entrevistados usam IA com frequência nos estudos, mas só cerca de 25% de 111 universidades públicas têm documento oficial sobre o tema (Alves e Santos, 2026).
>
> Problema: o aluno não erra por falta de regra escrita, erra por falta de julgamento quando a situação aperta. Com o prazo estourando, ele decide sozinho se declara o uso de IA, se omite ou se refaz, e só entende o peso da escolha depois da correção.
>
> Diferencial: é um jogo de decisões com consequência rastreável, sem sorte. Cada caso traz a regra real da disciplina, copiada do plano de ensino, e uma situação com trade-off. Exemplo: "faltam 10 minutos para o prazo e a IA escreveu a sua conclusão. Você declara e perde 15% da nota agora, ou omite e entrega completo?" A opção transparente cobra o custo na hora. O atalho não cobra nada na hora, mas soma pontos de dívida de autoria, descontados na defesa oral no fim da rodada. Se a dívida passar de 50 pontos, o aluno é reprovado na defesa. Cada escolha exige uma justificativa, julgada por uma rubrica de três perguntas: cita a regra da disciplina? Diz o que a IA fez? Diz o que o aluno fez? "Foi só pra adiantar" falha nas três. Não há cronômetro nem sorteio: a pressão está na história, e quem usa leitor de tela joga no próprio ritmo.
>
> Avaliação cruzada: antes de fechar a rodada, cada aluno recebe a justificativa anônima de um colega, aplica a mesma rubrica e escreve uma réplica de uma linha. Ninguém termina sem defender ou rebater um argumento alheio. O "Resumo da turma" mostra, para cada caso, quantos escolheram cada opção e as justificativas mais e menos bem avaliadas pelos colegas. O monitor conduz o debate a partir delas, sem precisar ler 30 respostas.
>
> Curadoria: os alunos propõem só a situação e as duas opções, que entram como rascunho. O custo e a dívida são definidos pelo monitor na aprovação, não pelo aluno. Para aprovar, ele responde a um checklist: a regra veio de um plano de ensino real? As duas opções são defensáveis? Custo e dívida estão calibrados? O programa também recusa situação repetida. Só casos aprovados entram no jogo.
>
> Custo ambiental: nos casos dessa categoria, o atalho é usar um modelo grande na nuvem quando um modelo leve e local resolveria. Além da dívida individual, essa escolha gasta um orçamento de energia compartilhado pela turma durante a aula. Quando o orçamento acaba, a opção do modelo grande some para todos, e no fim a turma vê quantas vezes ela foi escolhida e com quais justificativas.
>
> Como funciona: tudo é CRUD em JSON no terminal. Os casos podem ser cadastrados, listados, editados, excluídos e aprovados, e as jogadas e avaliações ficam registradas. As categorias de caso são integridade, privacidade de dados e custo ambiental. Na aula, a turma joga em sequência no computador do monitor, então casos, jogadas e orçamento ficam nos mesmos arquivos.

## 6. Canvas de Modelagem Prática e telas

**Entidade:** Caso

| Campo | Tipo | Quem preenche | Regra |
|---|---|---|---|
| `id` | número | programa | maior id + 1 |
| `disciplina` | texto | aluno | não pode ficar vazio |
| `categoria` | texto | aluno | integridade, privacidade ou ambiental |
| `regra` | texto | aluno | não pode ficar vazio |
| `situacao` | texto | aluno | não pode ficar vazio nem repetir a de outro caso |
| `opcao_transparente` | texto | aluno | não pode ficar vazio |
| `opcao_atalho` | texto | aluno | não pode ficar vazio |
| `custo` | número | monitor | de 0 a 100 |
| `divida` | número | monitor | de 0 a 100 |
| `explicacao` | texto | monitor | não pode ficar vazio |
| `status` | texto | programa | começa como rascunho; vira aprovado pelo monitor |

| Operação | Tipo | O que o usuário faz | O que o sistema faz |
|---|---|---|---|
| Propor | Create | preenche disciplina, categoria, regra, situação e opções | valida, recusa situação repetida e salva como rascunho |
| Listar | Read | escolhe a opção 2 | mostra todos os casos, com o status |
| Editar | Update | informa o id e os novos valores | mantém o que ficou em branco e salva |
| Aprovar | Update | responde ao checklist e define custo, dívida e explicação | só aprova se o checklist passar; valida os números |
| Excluir | Delete | informa o id e confirma | remove o caso e salva |
| Jogar | — | escolhe A ou B e justifica cada caso | calcula a nota, cobra a dívida na defesa oral e salva a jogada |

**Regra de pontuação**

- Em cada caso, a opção A vale 100 menos o custo, e a opção B vale 100.
- A nota antes da defesa é a média dos casos.
- A dívida é a soma das dívidas dos atalhos, mais 5 pontos para cada pergunta da rubrica respondida com "não".
- A nota final é a nota antes da defesa menos a dívida, com mínimo de 0. Dívida acima de 50 reprova na defesa oral.

**Requisitos**

| Prioridade | Requisito |
|---|---|
| Essencial | Salvar os casos e as jogadas entre uma execução e outra. |
| Essencial | Recusar campo obrigatório vazio, opção fora da lista e número fora de 0 a 100. |
| Essencial | Recusar situação repetida e pedir confirmação antes de excluir. |
| Essencial | Só casos aprovados entram no jogo. |
| Desejável | Defesa oral com a rubrica de três perguntas. |
| Opcional | Avaliação cruzada, resumo da turma, orçamento de energia e comando "Importar" (próxima versão). |

**Esboço das telas**

```
+-- Menu ----------------------+      +-- Propor caso -------------------+
| 1. Propor caso (aluno)       |  1   | Disciplina: ______               |
| 2. Listar casos              | ---> | Categoria: ______                |
| 3. Editar caso               |      | Regra da disciplina: ______      |
| 4. Aprovar caso (monitor)    |      | Situação: ______                 |
| 5. Excluir caso              |      | Opção A, transparente: ______    |
| 6. Jogar                     |      | Opção B, atalho: ______          |
| 0. Sair                      |      +----------------------------------+
+------------------------------+
     | 4                                  | 6
     v                                    v
+-- Aprovar caso --------------+   +-- Jogar --------------------------+
| A regra veio de um plano     |   | Regra: ...                        |
| de ensino real? (sim/não)    |   | Situação: ...                     |
| As duas opções são           |   |  A) ... (custo agora: 15)         |
| defensáveis? (sim/não)       |   |  B) ... (custo agora: 0)          |
| Custo da opção A: __         |   | Sua escolha (a/b): _              |
| Dívida da opção B: __        |   | Justifique em uma linha: ______   |
| Calibrados? (sim/não)        |   +-----------------------------------+
| Explicação: ______           |                  |
+------------------------------+                  v
                                   +-- Defesa oral --------------------+
                                   | Atalho no caso 3: dívida de 20.   |
                                   | Sua justificativa cita a regra?   |
                                   | Nota final: 35.0                  |
                                   +-----------------------------------+
```

## Próximos passos

O texto validado na etapa 5 descreve o produto completo. Esta prova de conceito implementa o CRUD de casos, a aprovação pelo monitor, o jogo e a defesa oral. Ficam para a próxima versão:

- avaliação cruzada anônima entre colegas;
- "Resumo da turma", com a contagem das escolhas de cada caso;
- orçamento de energia compartilhado nos casos de custo ambiental;
- comando "Importar", para juntar as jogadas de várias duplas.

---

# Declaração de uso de IA

Usei o Claude (Anthropic) neste projeto para:

- buscar e conferir as fontes da Desk Research e sugerir o resumo de cada uma;
- sugerir o tema e redigir o rascunho das etapas 1 a 6;
- reescrever, a cada tentativa, o texto enviado ao Gem da etapa 5, com base nas críticas que ele deu;
- redigir o rascunho do parágrafo de risco da etapa 5;
- escrever o código de `app.py` (a primeira versão e a versão do jogo), os casos de exemplo e este README;
- testar o programa e preparar um roteiro para o vídeo;
- editar o vídeo: cortar da nossa gravação as conversas fora do roteiro, as repetições e as pausas de digitação, e colocar por cima o título, as legendas de cada parte e as setas nas linhas que a gente explica. Tudo o que aparece na tela e se ouve é da nossa gravação.

Também usei o Gem de validação da disciplina (Gemini) para avaliar a ideia na etapa 5.

O que eu fiz:

- pensei na ideia junto com o colega Davi;
- rodei e conferi o código da primeira versão;
- rodei a validação no Gem seis vezes, li as críticas e tirei o print da nota final;
- rodei o programa final e tirei os prints de cada operação;
- gravei o vídeo com o Davi, rodando o programa e explicando o código ao vivo.
