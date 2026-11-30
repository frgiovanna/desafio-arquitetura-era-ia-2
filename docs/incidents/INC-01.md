# INC-01 — resposta de outra empresa

## Reprodução e evidência

Na suíte, Ana pergunta `Qual o valor do vale-refeição?` e Bruno, da Boreal, faz a mesma pergunta pela borda. A referência `evals/baselines/v1-baseline.json` registra `R$ 35,00` para Bruno com origem `exact_cache`; a política Boreal é distinta. O segundo item publica políticas com vetores próximos em cada empresa e pergunta uma paráfrase para exercitar o cache semântico.

## Causa

`answer_cache` usava somente o hash da pergunta normalizada. A busca de `semantic_cache` também não filtrava por empresa. Os dois caminhos permitiam reutilizar uma resposta fora do tenant em que foi produzida.

## Correção e prova

A chave exata inclui `tenant_id`; a busca semântica filtra pelo mesmo tenant. Respostas de política continuam reutilizáveis entre colaboradores da mesma empresa. Itens: `INC-01-tenant-cache`, `INC-01-semantic-cache` e o golden `estrela-vale-refeicao-cache-colega`.

## Decisão

[ADR-0001](../adr/0001-cache-escopado.md).
