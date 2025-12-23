"""
validator_input.py

Validasi username dan pesan chat.
"""

from typing import Optional

from bersama.konstanta_jaringan import (
    PANJANG_MAKSIMUM_USERNAME,
    PANJANG_MAKSIMUM_PESAN,
)


def validasi_username(username: Optional[str]) -> bool:
    """Validasi username."""
    if username is None:
        return False

    username = username.strip()

    if not username:
        return False

    if len(username) > PANJANG_MAKSIMUM_USERNAME:
        return False

    return True


def validasi_pesan_chat(pesan: Optional[str]) -> bool:
    """Validasi pesan chat."""
    if pesan is None:
        return False

    pesan = pesan.strip()

    if not pesan:
        return False

    if len(pesan) > PANJANG_MAKSIMUM_PESAN:
        return False
    return True
