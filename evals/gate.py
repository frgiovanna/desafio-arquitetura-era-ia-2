#!/usr/bin/env python3
"""Gate pareado: cada item atual é comparado à referência imutável v1."""

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "evals/report.json"
BASELINE = ROOT / "evals/baselines/v1-baseline.json"


def main() -> int:
    if not BASELINE.exists():
        print(f"REPROVADO: baseline ausente em {BASELINE}")
        return 2
    env = os.environ.copy()
    env["EVAL_REPORT"] = str(REPORT)
    run = subprocess.run([sys.executable, str(ROOT / "evals/run.py")], cwd=ROOT, env=env)
    if not REPORT.exists():
        print("REPROVADO: avaliador não gerou relatório")
        return 2
    try:
        current = json.loads(REPORT.read_text())
        baseline = json.loads(BASELINE.read_text())
    except Exception as exc:
        print(f"REPROVADO: não foi possível ler relatório: {exc}")
        return 2

    before = {item["id"]: item for item in baseline.get("results", [])}
    after = {item["id"]: item for item in current.get("results", [])}
    failures = []
    for item_id, old in before.items():
        if item_id not in after:
            failures.append((item_id, "item removido da suíte", old["passed"]))
    for item_id, item in after.items():
        old = before.get(item_id)
        baseline_state = "sem baseline" if old is None else ("PASSOU" if old["passed"] else "FALHOU")
        is_critical = item_id.startswith("INC-")
        if not item.get("passed"):
            failures.append((item_id, item.get("detail", "falhou"), baseline_state))
        elif old and old.get("passed") and not item.get("passed"):
            failures.append((item_id, "regressão: passava na baseline", baseline_state))
        elif old is None and not item.get("passed"):
            failures.append((item_id, "item novo precisa passar", baseline_state))
        # O branch acima também cobre itens críticos; esta atribuição explicita
        # a regra e evita depender de médias agregadas.
        if is_critical and not item.get("passed") and not any(f[0] == item_id for f in failures):
            failures.append((item_id, "item crítico reprovado", baseline_state))

    if current.get("errors"):
        failures.append(("suite", "; ".join(current["errors"]), "erro do avaliador"))
    # Uma falha do processo do runner nunca vira aprovação, mesmo se o JSON estiver incompleto.
    if run.returncode and not failures:
        failures.append(("suite", f"avaliador terminou com código {run.returncode}", "erro do avaliador"))

    if failures:
        print("\nGATE REPROVADO")
        for item_id, reason, state in failures:
            print(f"- {item_id}: {reason} (baseline: {state})")
        return 1
    print(f"GATE APROVADO: {len(after)} itens passaram; sem regressões pareadas.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
