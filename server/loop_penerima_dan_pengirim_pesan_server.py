"""
loop_penerima_dan_pengirim_pesan_server.py

Broadcast pesan ke seluruh client aktif.
"""

from typing import Dict, Any

from bersama.pengodean_dan_penguraian_pesan import encode_pesan
from server.registri_klien_aktif import ambil_semua_client


def kirim_pesan_ke_semua_client(pesan: Dict[str, Any]) -> None:
    """Kirim pesan ke seluruh client yang sedang aktif."""
    data_bytes = encode_pesan(pesan)
    client_aktif = ambil_semua_client()

    for socket_client in list(client_aktif.keys()):
        try:
            socket_client.sendall(data_bytes)
        except (BrokenPipeError, ConnectionResetError, OSError):
            try:
                socket_client.close()
            except OSError:
                pass
