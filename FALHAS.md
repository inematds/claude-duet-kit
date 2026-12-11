# Falhas corrigidas

| Data | O que quebrou | Menor correção | Tipo |
| --- | --- | --- | --- |
| 2026-12-11 | Os exemplos EN/ES ainda dependiam de traduções das saídas de terminal e traziam o fuso de São Paulo. | Localizar as mensagens com `--lang`, deixar o fuso a preencher e testar as saídas. | prompt |
| 2026-12-11 | Guia e checklist instruíam a assumir o navegador para fazer login. | Usar o pedido seguro para entrar e assumir só para concluir uma etapa. | prompt |
| 2026-12-11 | O banner de Como funciona excedeu a largura disponível. | Aplicar à figura a classe responsiva do modelo. | prompt |
| 2026-12-11 | O Git ignorou as amostras JSON junto com os arquivos pessoais. | Restringir as duas regras de exclusão à raiz do kit. | infra |
