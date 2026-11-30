# INC-06 — CPF e salário em telemetria

## Reprodução e evidência

Em production, faça uma pergunta pessoal por Ana e consulte `http://localhost:16686/api/traces?service=vereda-assistant&limit=500`. A aplicação recebida anexava o texto do prompt ao span raiz; o trace continha `418.273.905-61` e `R$ 4.850,00`. A baseline do avaliador confirma ambos os valores.

## Causa

A telemetria capturava pergunta, prompt e resposta indiscriminadamente e exportava direto ao Jaeger. O bloco de colaborador enviado ao modelo também carregava CPF e salário, embora não fossem necessários para saldo ou benefícios.

## Correção e prova

Production registra metadados sem conteúdo. Development pode registrar pergunta, resposta e mensagens do modelo. CPF e salário foram removidos do contexto do modelo. Em ambos os ambientes, o OpenTelemetry Collector remove formatos de CPF e salário antes de exportar ao Jaeger. `INC-06-no-personal-telemetry` exige traces existentes e procura os valores conhecidos do fixture do RH.

## Decisão

[ADR-0005](../adr/0005-telemetria-com-redacao.md).
