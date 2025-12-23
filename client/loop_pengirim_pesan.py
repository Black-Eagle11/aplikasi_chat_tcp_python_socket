"""
loop_pengirim_pesan.py
Loop pengirim pesan ke server.
"""

import socket
from datetime import datetime

from bersama.pengodean_dan_penguraian_pesan import encode_pesan
from bersama.spesifikasi_protokol_chat import (
    TIPE_PESAN_CHAT,
    TIPE_PESAN_LEAVE,
    KUNCI_TIPE_PESAN,
    KUNCI_USERNAME,
    KUNCI_ISI_PESAN,
    KUNCI_WAKTU,
)
from bersama.validator_input import validasi_pesan_chat


def loop_pengirim_pesan(
    socket_client: socket.socket,
    username: str,
    fungsi_ambil_input,
) -> None:
    try:
        while True:
            pesan_user = fungsi_ambil_input()
            if pesan_user is None:
                continue

            if pesan_user.lower() in {"/keluar", "/exit", "/quit"}:
                socket_client.sendall(encode_pesan({
                    KUNCI_TIPE_PESAN: TIPE_PESAN_LEAVE,
                    KUNCI_USERNAME: username,
                    KUNCI_ISI_PESAN: "",
                    KUNCI_WAKTU: datetime.now().strftime("%H:%M:%S"),
                }))
                break

            if not validasi_pesan_chat(pesan_user):
                continue

            socket_client.sendall(encode_pesan({
                KUNCI_TIPE_PESAN: TIPE_PESAN_CHAT,
                KUNCI_USERNAME: username,
                KUNCI_ISI_PESAN: pesan_user,
                KUNCI_WAKTU: datetime.now().strftime("%H:%M:%S"),
            }))
    except (BrokenPipeError, ConnectionResetError, OSError):
        pass
