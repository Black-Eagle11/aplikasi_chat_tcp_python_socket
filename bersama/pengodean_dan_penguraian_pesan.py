"""
pengodean_dan_penguraian_pesan.py
Encode & decode pesan chat (dict ↔ bytes) dengan delimiter.
"""

import json
from typing import Dict, Any

from bersama.konstanta_jaringan import ENCODING_TEKSTUAL
from bersama.spesifikasi_protokol_chat import STRUKTUR_PESAN_STANDAR


DELIMITER_PESAN = "\n"


def encode_pesan(pesan: Dict[str, Any]) -> bytes:
    """
    Dict → bytes (siap dikirim via socket).
    Ditambahkan delimiter agar aman di TCP stream.
    """
    pesan_lengkap = STRUKTUR_PESAN_STANDAR.copy()
    pesan_lengkap.update(pesan)

    json_string = json.dumps(pesan_lengkap, ensure_ascii=False)
    return (json_string + DELIMITER_PESAN).encode(ENCODING_TEKSTUAL)


def decode_pesan(data_bytes: bytes) -> Dict[str, Any]:
    """
    Bytes → dict.
    Asumsi data_bytes berisi SATU JSON utuh (tanpa delimiter).
    """
    try:
        json_string = data_bytes.decode(ENCODING_TEKSTUAL).strip()
        if not json_string:
            return {}
        return json.loads(json_string)
    except (UnicodeDecodeError, json.JSONDecodeError):
        return {}
