"""
aplikasi_utama_server.py
"""

from server.inisialisasi_socket_server import buat_socket_server
from server.pengelola_koneksi_klien import buat_thread_client
from server.konfigurasi_server import MODE_DAEMON_THREAD


def jalankan_server() -> None:
    socket_server = buat_socket_server()

    print("[SERVER] Server chat TCP berjalan")
    print("[SERVER] Menunggu client terhubung...")

    try:
        while True:
            socket_client, alamat_client = socket_server.accept()
            buat_thread_client(
                socket_client=socket_client,
                alamat_client=alamat_client,
                daemon=MODE_DAEMON_THREAD,
            )
    except KeyboardInterrupt:
        print("\n[SERVER] Server dihentikan")
    finally:
        socket_server.close()
