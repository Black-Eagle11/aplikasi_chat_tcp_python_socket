"""
ui_konsol_chat.py

Antarmuka pengguna berbasis konsol untuk aplikasi chat TCP.
"""

import sys
from typing import Optional


def tampilkan_header_aplikasi() -> None:
    print("=" * 45)
    print("      APLIKASI CHAT TCP - PYTHON")
    print("=" * 45)


def minta_username() -> str:
    while True:
        username = input("Username : ").strip()
        if username:
            return username
        print("Username tidak boleh kosong.")


def ambil_input_pesan() -> Optional[str]:
    try:
        return input("> ")
    except EOFError:
        return None


def tampilkan_pesan(
    tipe_pesan: str,
    username: str,
    isi_pesan: str,
    waktu: str,
) -> None:
    if tipe_pesan == "SYSTEM":
        print(f"[{waktu}] [SYSTEM] {isi_pesan}")
    elif tipe_pesan in {"JOIN", "LEAVE"}:
        print(f"[{waktu}] * {isi_pesan}")
    else:
        print(f"[{waktu}] [{username}] {isi_pesan}")

    sys.stdout.flush()
