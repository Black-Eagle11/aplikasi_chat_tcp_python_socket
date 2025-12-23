"""
aplikasi_utama_client.py
Orkestrator utama client chat TCP.
"""

import threading
from datetime import datetime

from client.inisialisasi_socket_client import buat_socket_client
from client.loop_penerima_pesan import loop_penerima_pesan
from client.loop_pengirim_pesan import loop_pengirim_pesan
from client.ui_konsol_chat import (
    tampilkan_header_aplikasi,
    minta_username,
    ambil_input_pesan,
    tampilkan_pesan,
)
from bersama.pengodean_dan_penguraian_pesan import encode_pesan
from bersama.spesifikasi_protokol_chat import (
    TIPE_PESAN_JOIN,
    KUNCI_TIPE_PESAN,
    KUNCI_USERNAME,
    KUNCI_ISI_PESAN,
    KUNCI_WAKTU,
)


def jalankan_client() -> None:
    tampilkan_header_aplikasi()
    username = minta_username()

    socket_client = buat_socket_client()

    pesan_join = {
        KUNCI_TIPE_PESAN: TIPE_PESAN_JOIN,
        KUNCI_USERNAME: username,
        KUNCI_ISI_PESAN: "",
        KUNCI_WAKTU: datetime.now().strftime("%H:%M:%S"),
    }
    socket_client.sendall(encode_pesan(pesan_join))

    threading.Thread(
        target=loop_penerima_pesan,
        args=(socket_client, tampilkan_pesan),
        daemon=True,
    ).start()

    loop_pengirim_pesan(
        socket_client=socket_client,
        username=username,
        fungsi_ambil_input=ambil_input_pesan,
    )

    socket_client.close()
