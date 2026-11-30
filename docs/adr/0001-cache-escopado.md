# ADR-0001 — escopar cache e evitar cache de resposta pessoal

- **Status:** aceito
- **Nível:** arquitetura de aplicação

## Contexto

O hash exato e a busca vetorial ignoravam o tenant. O mesmo código também cacheava dados pessoais, que variam por colaborador e podem mudar no RH.

## Decisão

O cache de políticas é separado por `tenant_id`. Perguntas classificadas como pessoais consultam o RH em toda requisição e não leem nem gravam no cache exato ou semântico. Respostas de política continuam compartilhadas pelos colaboradores da mesma empresa.

## Consequências e prova

O custo de perguntas pessoais permanece por chamada; isso evita dados pessoais obsoletos ou compartilhados. Itens `INC-01-tenant-cache`, `INC-01-semantic-cache`, `INC-02-personal-cache` e `estrela-vale-refeicao-cache-colega` observam a separação e a reutilização permitida.
