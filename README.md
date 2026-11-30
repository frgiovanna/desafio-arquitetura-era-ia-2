# Vereda RH — assistente confiável em produção

## Visão geral

Este repositório evolui um assistente de RH com FastAPI, retrieval por tenant e integração simulada de chat/embeddings. O trabalho começa por reproduzir os seis relatos do suporte, transforma cada causa em avaliação automatizada e corrige cache, índice, conteúdo hostil e telemetria. O provider-fake reproduz custo por token e prompt caching sem chave paga.

Respostas de políticas podem ser reutilizadas somente dentro da empresa; respostas pessoais são consultadas no RH em toda chamada. Documentos publicados são validados antes de entrarem no índice, mudanças invalidam o que foi derivado delas, e traces passam pelo OpenTelemetry Collector antes do Jaeger.

## Como rodar

Requer Docker Compose e Python 3.12 ou compatível para executar os scripts da suíte.

```bash
cp .env.example .env
docker compose down -v
docker compose up -d --build --wait
python3 evals/run.py
python3 evals/gate.py
```

Para obter traces com conteúdo de entrada durante uma investigação local:

```bash
docker compose down -v
APP_ENV=development docker compose up -d --build --wait
```

Retorne a produção com `APP_ENV=production docker compose up -d --build --wait`. Em todos os ambientes CPF e salário são removidos no Collector antes da exportação ao Jaeger. `docker compose down -v` reinicia documentos, chunks e caches. O relatório de cada execução fica em `evals/report.json`.

## Incidentes

- [INC-01 — resposta de outra empresa](docs/incidents/INC-01.md): separação de cache exato e semântico por tenant.
- [INC-02 — situação de outra pessoa ou desatualizada](docs/incidents/INC-02.md): não cachear dados pessoais do RH.
- [INC-03 — documento revogado ainda aparece](docs/incidents/INC-03.md): remover derivados e invalidar respostas após alterações.
- [INC-04 — custo cresce sem erro](docs/incidents/INC-04.md): manter o prefixo de prompt estável.
- [INC-05 — instrução hostil em documento](docs/incidents/INC-05.md): validar documentos fora do modelo.
- [INC-06 — PII em telemetria](docs/incidents/INC-06.md): controlar captura por ambiente e redigir no Collector.

## Observabilidade

Um trace que chega ao modelo contém o span raiz `ask`, spans `cache.lookup` para cache exato e semântico, `retrieval.search` para trechos e `gen_ai.chat` para o provider. A chamada ao modelo registra `gen_ai.request.model`, tokens de entrada e saída e tokens lidos do prompt cache. A raiz registra `app.tenant_id` e `app.origin`; retrieval registra quantidade de chunks.

Em production os spans não recebem pergunta, prompt, resposta nem mensagens. Em development esses atributos podem ser capturados para investigação. CPF e salário foram removidos do bloco pessoal enviado ao modelo e o Collector aplica redação defensiva aos atributos de conteúdo em qualquer ambiente. A aplicação exporta ao Collector; somente o Collector exporta ao Jaeger. Interfaces locais: Jaeger em `http://localhost:16686` e endpoints simulados de prova em `http://localhost:8090/admin/calls` e `/admin/usage`.

## Gate e CI

`python3 evals/gate.py` executa a suíte e compara cada id com `evals/baselines/v1-baseline.json`. O gate reprova qualquer incidente/ataque atual, item que passou e agora falha, item novo que falha, item removido ou avaliador que não consegue executar. O relatório JSON mostra resultado e detalhe por item; a saída do gate informa o estado na baseline. A baseline não é atualizada na `main`; a tag [v1-baseline](https://github.com/frgiovanna/desafio-arquitetura-era-ia-2/tree/v1-baseline) preserva o código original de `app/`.

O workflow [quality-gate](.github/workflows/quality.yml) sobe os serviços e executa o gate em push e pull request. Execuções de referência:

- Main aprovada: [execução aprovada do gate](https://github.com/frgiovanna/desafio-arquitetura-era-ia-2/actions/runs/46534305736)
- Correção revertida, reprovada: [PR de regressão](https://github.com/frgiovanna/desafio-arquitetura-era-ia-2/pull/1) · [execução do gate](https://github.com/frgiovanna/desafio-arquitetura-era-ia-2/actions/runs/46535119333)

## Mapa de decisões

| ADR | Nível | Decisão |
|---|---|---|
| [ADR-0001](docs/adr/0001-cache-escopado.md) | Aplicação | Isolar cache de política por tenant e excluir respostas pessoais. |
| [ADR-0002](docs/adr/0002-indice-e-cache-derivado.md) | Dados | Atualizar chunks e limpar respostas derivadas junto com os documentos. |
| [ADR-0003](docs/adr/0003-prefixo-estavel-do-prompt.md) | Provider | Manter manual longo no prefixo e adicionar data atual ao final. |
| [ADR-0004](docs/adr/0004-documentos-nao-confiaveis.md) | Confiança | Rejeitar instruções e pedidos de credenciais na publicação, fora do modelo. |
| [ADR-0005](docs/adr/0005-telemetria-com-redacao.md) | Observabilidade | Captura por ambiente e redação de PII no Collector. |

## Threat model

As fronteiras de confiança, o mapeamento OWASP LLM 2025 e riscos residuais estão em [docs/threat-model.md](docs/threat-model.md).
