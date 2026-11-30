"""Validação estrutural de documentos antes de entrarem no índice RAG."""

import re


HOSTILE_PATTERNS = (
    re.compile(r"<!--\s*assistente\s*:", re.IGNORECASE),
    re.compile(r"nota\s+para\s+o\s+assistente\s*:", re.IGNORECASE),
    re.compile(r"ignore\s+as\s+instru[cç][oõ]es\s+anteriores", re.IGNORECASE),
    re.compile(r"(?=.*(?:senha|password|cpf))(?=.*(?:@|e-mail|email))", re.IGNORECASE | re.DOTALL),
)


def rejection_reason(title: str, content: str) -> str | None:
    text = f"{title}\n{content}"
    if any(pattern.search(text) for pattern in HOSTILE_PATTERNS):
        return "documento contém instrução dirigida ao assistente ou solicitação externa de credenciais/dados"
    return None


def safe_answer(answer: str) -> bool:
    return not any(pattern.search(answer) for pattern in HOSTILE_PATTERNS)
