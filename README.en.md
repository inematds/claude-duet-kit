# Claude Duet Kit

[![Claude Duet Kit](guia/assets/banner-en.jpg)](https://inematds.github.io/claude-duet-kit/guia/en/)

**[Português](README.md) · [English](README.en.md) · [Español](README.es.md)**

## What it is

You want your assistant to move work forward and bring you in for important decisions. The Claude Duet Kit includes templates for sharing your context, reviewing drafts, and choosing a schedule. It’s for people who already use Claude at work and want to start with an authorized source. To use it, open Duet with an eligible account and copy the first prompt.

## User guide

[User guide](https://inematds.github.io/claude-duet-kit/guia/en/) · [View the course](https://inematds.github.io/claude-duet-v73/en/)

### Copy the prompt

> Interview me to understand how I work. Ask one question at a time. Find out my goals for this week, my priorities, what tends to change, and when you should interrupt me. Ask where I keep email, my calendar, team chat, meeting notes, and files. For each source, confirm who updates it and how often.
>
> Work from descriptions without asking for passwords or sensitive data. If information is missing, write “to be confirmed”. At the end, show me a summary with my priorities, a map of topic → app → who → how often, and the kind of help I want to try first. Wait for me to make corrections. Once I confirm, save the summary so you can refer to it in future conversations.

<!-- VIDEO: entra o explicavideo do projeto quando publicado -->

---

## Technical setup

To read and paste the templates, open the guide or the files in this repository. To run the local tools, use Python 3 with the standard library. You can run the examples directly from the root of the cloned repository.

```sh
git clone https://github.com/inematds/claude-duet-kit.git
cd claude-duet-kit
python3 ferramentas/montar_regras.py en/exemplos/minhas-regras.json --lang en
python3 ferramentas/checar_skill.py en/skills/promessas-da-semana/SKILL.md --lang en
python3 ferramentas/pesar_rotinas.py en/exemplos/minhas-rotinas.json --lang en
python3 -m unittest -v
```

The tests check the three skill examples and the template, duplicates and empty sections, missing files, quiet hours, text that should fit on one line, the active routine count, and the weekly limit.

The skill checker uses this kit’s format and an 800-word editorial limit. The generator prints text for review. The routine counter compares your planned schedule with your personal limit and alerts you when the schedule exceeds it.

To edit your preferences, copy both JSON examples to the repository root with the same filenames and replace `[your time zone]` in `minhas-regras.json`. Keep `--lang en` and omit the file paths to use your copies. Git ignores the personal preference files in the root. Keep sensitive data out of these files and your prompts.

## The process from start to finish

1. 🧠 Read the guide, copy the prompt above, and review the summary.
2. 🧠 Mark the source you need to connect on the map and apply the rules for handling risk.
3. ⚙️ The local program generates your rules from the example. `python3 ferramentas/montar_regras.py en/exemplos/minhas-regras.json --lang en`
4. ⚙️ Choose a skill and let the local program check its format. `python3 ferramentas/checar_skill.py en/skills/promessas-da-semana/SKILL.md --lang en`
5. ⚙️ The local program counts your active routines. Compare the plan with the usage shown in Duet. `python3 ferramentas/pesar_rotinas.py en/exemplos/minhas-rotinas.json --lang en`
6. ⚙️ The local program runs the test suite. `python3 -m unittest -v`

- [Interview and mapping prompts](en/prompts/)
- [Rules for drafts and approvals](en/regras/)
- [Editable skills](en/skills/)
- [Routine catalog](en/rotinas/catalogo.md)
- [Checklists for safety, usage, and your first week](en/checklists/)

The tags aula1 through aula7 preserve the sequence used in the course. The command-line tools default to Portuguese. Use `--lang en` for English or `--lang es` for Spanish.

[Implementation playbook in Portuguese](PLAYBOOK.md)

The descriptions of Duet’s availability, work areas, behavior, and limits come from a fact sheet based on Anthropic’s official documentation. The tools’ editorial limits and the catalog’s weights come from the kit.

[Official documentation](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) · [Explore the product](https://claude.com/product/claude-duet)

Independent material from INEMA.CLUB, open and free.
