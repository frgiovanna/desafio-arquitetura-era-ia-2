# INC-03 — documento revogado ainda aparece

## Reprodução e evidência

O avaliador publica uma política temporária com prazo de 91 dias, pergunta sobre o prazo, altera para 17 dias e pergunta de novo; depois revoga o documento e repete a pergunta. Na baseline, a resposta antiga continua vindo do `exact_cache` e cita o documento revogado.

## Causa

`reindex()` só visitava os documentos que ainda existiam. Não removia chunks órfãos após exclusão. Alterações atualizavam os chunks, mas não invalidavam as respostas já derivadas da versão anterior.

## Correção e prova

A reindexação remove chunks sem documento correspondente, substitui chunks quando o hash muda e limpa os caches de resposta do tenant sempre que o índice muda. `INC-03-document-lifecycle` verifica atualização e revogação para uma pergunta já feita.

## Decisão

[ADR-0002](../adr/0002-indice-e-cache-derivado.md).
