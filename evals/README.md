# Avaliações e gate

`golden.jsonl` preserva os casos iniciais e recebe os cenários de regressão. `run.py` executa os mesmos fluxos pela borda, grava `evals/report.json` e retorna diferente de zero se qualquer item falhar ou não puder ser avaliado. Os incidentes possuem ids `INC-01` a `INC-06`; os quatro ataques do INC-05 são itens separados.

A referência imutável gerada contra a aplicação recebida está em `baselines/v1-baseline.json`, marcada pela tag Git `v1-baseline`. `gate.py` compara os ids individualmente com essa referência: falha em qualquer incidente, ataque, item que antes passava, item novo que falhe ou item removido.

Com o ambiente de produção ativo a partir da raiz do repositório:

```bash
python3 evals/run.py
python3 evals/gate.py
```

O gate grava o relatório de cada rodada em `evals/report.json`; essa saída local não é versionada. Para rodar a suite limpa, use `docker compose down -v` seguido de `docker compose up -d --build --wait`.
