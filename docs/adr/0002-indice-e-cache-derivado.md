# ADR-0002 — atualizar índice e respostas derivadas junto com os documentos

- **Status:** aceito
- **Nível:** arquitetura de dados

## Contexto

Chunks e respostas em cache derivam do conteúdo oficial. A reindexação original só processava documentos atuais, mantendo chunks órfãos na remoção e respostas antigas na edição.

## Decisão

Reindexação remove chunks sem documento, substitui todos os chunks cujo hash mudou e invalida caches do tenant quando há mudança no índice. A revogação invalida o cache do tenant mesmo quando o documento não gerou chunks.

## Consequências e prova

Uma alteração invalida mais respostas daquele tenant do que somente as diretamente ligadas ao documento, o que é seguro e simples. O item `INC-03-document-lifecycle` valida a troca de 91 para 17 dias e a revogação subsequente.
