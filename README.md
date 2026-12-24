# Claude Duet Kit

[![Claude Duet Kit](guia/assets/banner.jpg)](https://inematds.github.io/claude-duet-kit/guia/)

**[Português](README.md) · [English](README.en.md) · [Español](README.es.md)**

## O que é

Você quer que seu assistente adiante o trabalho e chame você nas decisões importantes. O Claude Duet Kit reúne modelos para explicar o seu contexto, revisar rascunhos e escolher uma rotina. Foi feito para quem já usa Claude no trabalho e quer começar com uma fonte autorizada. Para usar, abra o Duet com uma conta elegível e copie o primeiro pedido.

## Guia de uso

[Guia de uso](https://inematds.github.io/claude-duet-kit/guia/) · [Ver o curso](https://inematds.github.io/claude-duet-v73/)

### Copiar o pedido

> Entreviste-me para entender como eu trabalho. Faça uma pergunta por vez. Descubra minhas metas para esta semana, minhas prioridades, o que costuma mudar e quando você deve me interromper. Pergunte onde moram e-mail, agenda, chat do time, notas de reuniões e arquivos. Para cada fonte, confirme quem atualiza e com que frequência.
>
> Trabalhe com descrições, sem pedir senhas nem dados sensíveis. Se faltar informação, escreva “a confirmar”. No fim, mostre um resumo com minhas prioridades, um mapa assunto → app → quem → frequência e o tipo de ajuda que quero começar a testar. Espere eu corrigir. Depois da minha confirmação, guarde o resumo para consultar em conversas futuras.

<!-- VIDEO: entra o explicavideo do projeto quando publicado -->

## Quanto custa

O guia e o kit são gratuitos. Para usar os pedidos, você precisa de um plano Pro, Max, Ultra ou Team do Claude, que inclui o Duet sem custo extra (informação de 11/12/2026). O uso conta no limite do plano. O kit não usa API paga. Confira o preço do plano no site oficial.

- **🧠 IA:** O Duet faz a entrevista, monta o mapa das fontes, usa as habilidades e cumpre as rotinas. Tudo isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** Três ferramentas opcionais em Python montam as regras, conferem a habilidade e contam as rotinas no seu computador, sem gastar IA.

## O que vem no kit

Este kit serve para você explicar seu contexto ao Claude Duet, definir o que ele só faz com sua aprovação e escolher rotinas que cabem na sua semana. Para isso, você recebe:

**As peças principais**

- **[Entrevista e mapa das fontes](prompts/)**: pergunta suas metas e prioridades e registra onde cada informação mora, quem atualiza e com que frequência.
- **[Regras de aprovação](regras/)**: separa o que o Duet pode fazer sozinho, o que pede sua aprovação e o que fica proibido.
- **[Três habilidades prontas](skills/)**: orienta o Claude a listar promessas da semana, rascunhar uma cobrança educada e achar horários livres.
- **[Molde de habilidade](skills/MODELO-SKILL.md)**: traz os campos para você escrever sua própria receita: entrada, passos, entregável e cuidados.
- **[Catálogo de rotinas](rotinas/catalogo.md)**: reúne cinco pedidos com horário para copiar, cada um com uma estimativa de esforço: baixo, médio ou alto.
- **[Listas de conferência](checklists/)**: guia sua primeira semana dia a dia e lembra o que conferir em segurança e no uso do plano.

**O que vem junto**

- **[Montador de regras](ferramentas/montar_regras.py)**: lê suas preferências e mostra um texto de regras para colar no Duet, com seu horário de silêncio.
- **[Verificador de habilidade](ferramentas/checar_skill.py)**: confere se a receita tem nome, descrição, as quatro seções preenchidas e até 800 palavras.
- **[Contador de rotinas](ferramentas/pesar_rotinas.py)**: soma as execuções planejadas na semana e avisa quando passam do teto que você definiu.
- **[Exemplos preenchidos](exemplos/)**: mostra um arquivo de regras e um de rotinas já prontos, para você copiar e trocar pelos seus dados.
- **[Playbook e testes](PLAYBOOK.md)**: explica a montagem passo a passo, da pasta vazia à primeira revisão, e testa se os programas funcionam.
- **[Modelos em inglês e espanhol](en/)**: traz os pedidos, regras, habilidades, rotinas, listas e exemplos nos dois idiomas.

---

## Instalação técnica

Para ler e colar os modelos, basta abrir o guia ou os arquivos deste repositório. Para rodar as ferramentas locais, use Python 3, com a biblioteca padrão. Os exemplos podem ser rodados direto da raiz do clone.

```sh
git clone https://github.com/inematds/claude-duet-kit.git
cd claude-duet-kit
python3 ferramentas/montar_regras.py exemplos/minhas-regras.json
python3 ferramentas/checar_skill.py skills/promessas-da-semana/SKILL.md
python3 ferramentas/pesar_rotinas.py exemplos/minhas-rotinas.json
python3 -m unittest -v
```

Os testes conferem os três exemplos de skill e o modelo, duplicatas e seções vazias, arquivos ausentes, horário de silêncio, texto que deveria ocupar uma linha, contagem de rotinas ativas e o teto semanal.

O verificador de skill usa o formato deste kit e um teto editorial de 800 palavras. O gerador imprime texto para revisão. O contador de rotinas compara a agenda planejada com seu teto pessoal e avisa quando ele é excedido.

Para editar suas preferências, copie os dois exemplos JSON para a raiz com os mesmos nomes e use as ferramentas sem argumentos. Os arquivos de preferências pessoais da raiz são ignorados pelo Git. Mantenha dados sensíveis fora desses arquivos e dos pedidos.

## O processo, do início ao fim

1. 🧠 Você lê o guia, copia o pedido acima e revisa o resumo.
2. 🧠 Você marca no mapa qual fonte precisa conectar e aplica as regras de risco.
3. ⚙️ O programa local gera as suas regras a partir do exemplo. `python3 ferramentas/montar_regras.py exemplos/minhas-regras.json`
4. ⚙️ Você escolhe uma skill e o programa local confere o formato. `python3 ferramentas/checar_skill.py skills/promessas-da-semana/SKILL.md`
5. ⚙️ O programa local conta suas rotinas ativas. Você compara o plano com o uso mostrado no Duet. `python3 ferramentas/pesar_rotinas.py exemplos/minhas-rotinas.json`
6. ⚙️ O programa local roda a suíte de testes. `python3 -m unittest -v`

- [Prompts de entrevista e mapa](prompts/)
- [Regras para rascunhos e aprovações](regras/)
- [Habilidades editáveis](skills/)
- [Catálogo de rotinas](rotinas/catalogo.md)
- Modelos para copiar em [inglês](en/) e [espanhol](es/).
- [Checklists de segurança, uso e primeira semana](checklists/)

As tags aula1 a aula7 preservam a sequência usada no curso. Os modelos e as saídas das ferramentas estão em português.

[Playbook de implementação em português](PLAYBOOK.md)

Disponibilidade, áreas, comportamento e limites do Duet foram descritos a partir da ficha de fatos baseada na documentação oficial da Anthropic. Os limites editoriais das ferramentas e os pesos do catálogo são do kit.

[Documentação oficial](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) · [Conheça o produto](https://claude.com/product/claude-duet)

Material independente do INEMA.CLUB, aberto e gratuito.
