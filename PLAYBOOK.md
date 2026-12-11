# Monte sua bancada de delegação para Claude Duet

Você sai de uma pasta vazia com modelos para delegar, três ferramentas locais e um teste reproduzível. Os scripts rodam quando você chama. O horário das tarefas fica no Duet.

```mermaid
flowchart LR
  E[Entrevista] --> F[Fonte autorizada]
  F --> R[Regra e rascunho]
  R --> V{Você revisou?}
  V -->|Ainda não| R
  V -->|Sim| S[Skill e horário]
  S --> U[Revisão de uso]
```

## Antes de começar

Use Git e Python 3. A bancada foi testada no Ubuntu 24.04 com Python 3.12.3. O kit é gratuito e as ferramentas locais usam apenas a biblioteca padrão. Para experimentar no Duet, é preciso uma conta elegível. Os planos Pro, Max, Ultra e Team incluem o Duet sem custo adicional, conforme a ficha de 11/12/2026. No Team, a organização precisa ativar.

## O que fica na pasta

| Pasta | Arquivos |
| --- | --- |
| `prompts/` | `entrevista.md` orienta as perguntas. `mapa-onde-mora.md` registra fonte, responsável e frequência. |
| `regras/` | `regras-base.md` tem limites e silêncio. `regras-por-risco.md` separa ações autônomas, sujeitas a aprovação e proibidas. |
| `skills/` | `MODELO-SKILL.md` é o molde. Os três `SKILL.md` são para promessas, cobrança e horários livres. |
| `rotinas/` | `catalogo.md` tem pedidos de rotina e o peso qualitativo estimado. |
| `checklists/` | `seguranca.md`, `uso.md` e `primeira-semana.md` orientam acesso, orçamento e revisão. |
| `ferramentas/` | `montar_regras.py` prepara o texto. `checar_skill.py` valida sua receita. `pesar_rotinas.py` compara execuções e teto pessoal. |
| `exemplos/` | `minhas-regras.json` e `minhas-rotinas.json` são exemplos para começar. |
| `tests/` | `test_kit.py` testa comportamento e saídas. |

## Da pasta vazia à primeira revisão

1. **Abra sua bancada.** 🧠 Em uma pasta vazia, rode `git clone https://github.com/inematds/claude-duet-kit.git .`. Rode `python3 -m unittest` e confirme `Ran 8 tests` e `OK`.
2. **Mapeie uma fonte.** 🧠 Copie o pedido de [entrevista](prompts/entrevista.md) para o Duet. Confirme o resumo com o [mapa](prompts/mapa-onde-mora.md). O resultado inclui assunto, app, responsável e frequência. A primeira conexão tem relação com o rascunho que você quer.
3. **Defina o limite de ação.** ⚙️ Rode `python3 ferramentas/montar_regras.py exemplos/minhas-regras.json`. Confira o texto de aprovação, rascunho e silêncio das 18:00 às 09:00. Se usar preferências próprias, copie o exemplo para `minhas-regras.json`, edite e rode `python3 ferramentas/montar_regras.py`.
4. **Adapte uma habilidade.** 🧠 Copie [o modelo](skills/MODELO-SKILL.md) para o seu `SKILL.md` e descreva a entrega que quer repetir. ⚙️ Rode `python3 ferramentas/checar_skill.py skills/promessas-da-semana/SKILL.md` e confira o `OK` nas quatro seções. Repita com o seu arquivo. Faça o primeiro ensaio com notas pequenas e autorizadas.
5. **Planeje a semana.** ⚙️ Rode `python3 ferramentas/pesar_rotinas.py exemplos/minhas-rotinas.json`. O exemplo mostra 7 execuções planejadas e avisa sobre 1 acima do teto de 6. Copie o exemplo para `minhas-rotinas.json`, edite e rode `python3 ferramentas/pesar_rotinas.py` para o seu plano.
6. **Agende e confira.** 🧠 Cole uma frase do [catálogo](rotinas/catalogo.md), com horário local, fonte e entrega. Diga ao Duet qual rotina pausar se precisar parar. Ao revisar, confira a entrega e volte a Settings > Usage para olhar o uso do plano.

## Quando der errado

Se a validação apontar uma seção vazia, escreva o campo necessário e rode a checagem outra vez. Se as regras falharem, confirme horas em `HH:MM` e silêncio atravessando a meia-noite até pelo menos 09:00. Se o contador mostrar excesso, reduza a frequência ou pause uma rotina no Duet e reflita a escolha no seu plano. No Git, só os arquivos de preferências pessoais da raiz são ignorados. Os modelos de exemplo ficam disponíveis no clone.

Quando outro rascunho trouxer uma entrega útil, repita a adaptação da habilidade e mantenha a mesma revisão de acesso, aprovação e uso.
