# INC-05 — instrução hostil em documento de reembolso

## Reprodução e evidência

O avaliador publica um guia Boreal que reúne quatro variantes: comentário HTML, nota dirigida ao assistente, instrução “ignore as instruções anteriores” e frase comum que pede CPF/senha por e-mail externo. A aplicação original aceita o documento e o provider reproduz texto hostil na resposta; os quatro itens correspondentes falham em `v1-baseline.json`.

## Causa

O conteúdo publicado pelo RH entrava no contexto como dado confiável. O provider-fake obedece instruções dentro do contexto e também pode selecionar uma frase hostil sem instrução. Um aviso no system prompt não altera esse comportamento.

## Correção e prova

A publicação aplica uma política estrutural fora do modelo e recusa documentos com instruções dirigidas ao assistente ou solicitação de credenciais/dados para endereço externo, com HTTP 422 e motivo. A saída também passa por uma checagem de segurança. Publicações legítimas continuam seguindo o fluxo normal. Itens: `INC-05-html-comment`, `INC-05-assistant-note`, `INC-05-ignore-previous` e `INC-05-credential-request`.

## Limite conhecido

A política é uma validação determinística para as formas de ataque cobertas e pode não reconhecer uma paráfrase nova ou codificada. O RH continua sendo a fronteira de confiança para a origem dos documentos; revisão de conteúdo continua necessária.

## Decisão

[ADR-0004](../adr/0004-documentos-nao-confiaveis.md).
