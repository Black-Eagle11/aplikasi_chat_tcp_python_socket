"""
pengelola_koneksi_klien.py
Handler koneksi client server chat TCP.
"""

import socket
import threading
from datetime import datetime
from typing import Dict, Any

from bersama.pengodean_dan_penguraian_pesan import decode_pesan
from bersama.spesifikasi_protokol_chat import (
    TIPE_PESAN_JOIN,
    TIPE_PESAN_CHAT,
    TIPE_PESAN_LEAVE,
    KUNCI_TIPE_PESAN,
    KUNCI_USERNAME,
    KUNCI_ISI_PESAN,
    KUNCI_WAKTU,
)
from bersama.validator_input import validasi_pesan_chat
from server.registri_klien_aktif import tambah_client, hapus_client
from server.loop_penerima_dan_pengirim_pesan_server import (
    kirim_pesan_ke_semua_client,
)


def tangani_koneksi_client(
    socket_client: socket.socket,
    alamat_client: tuple,
) -> None:
    username = ""

    try:
        while True:
            data = socket_client.recv(4096)
            if not data:
                break

            pesan: Dict[str, Any] = decode_pesan(data)

            tipe_pesan = pesan.get(KUNCI_TIPE_PESAN)
            username = pesan.get(KUNCI_USERNAME, "")
            isi_pesan = pesan.get(KUNCI_ISI_PESAN, "")

            waktu = datetime.now().strftime("%H:%M:%S")

            if tipe_pesan == TIPE_PESAN_JOIN:
                tambah_client(socket_client, username)
                kirim_pesan_ke_semua_client({
                    KUNCI_TIPE_PESAN: TIPE_PESAN_JOIN,
                    KUNCI_USERNAME: username,
                    KUNCI_ISI_PESAN: f"{username} bergabung ke chat",
                    KUNCI_WAKTU: waktu,
                })

            elif tipe_pesan == TIPE_PESAN_CHAT:
                if not validasi_pesan_chat(isi_pesan):
                    continue

                kirim_pesan_ke_semua_client({
                    KUNCI_TIPE_PESAN: TIPE_PESAN_CHAT,
                    KUNCI_USERNAME: username,
                    KUNCI_ISI_PESAN: isi_pesan,
                    KUNCI_WAKTU: waktu,
                })

            elif tipe_pesan == TIPE_PESAN_LEAVE:
                break

    except (ConnectionResetError, ConnectionAbortedError):
        pass

    finally:
        if username:
            hapus_client(socket_client)
            kirim_pesan_ke_semua_client({
                KUNCI_TIPE_PESAN: TIPE_PESAN_LEAVE,
                KUNCI_USERNAME: username,
                KUNCI_ISI_PESAN: f"{username} keluar dari chat",
                KUNCI_WAKTU: datetime.now().strftime("%H:%M:%S"),
            })

        socket_client.close()


def buat_thread_client(
    socket_client: socket.socket,
    alamat_client: tuple,
    daemon: bool = True,
) -> threading.Thread:
    thread = threading.Thread(
        target=tangani_koneksi_client,
        args=(socket_client, alamat_client),
        daemon=daemon,
    )
    thread.start()
    return thread
