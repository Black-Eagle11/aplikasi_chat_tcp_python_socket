"""
konfigurasi_client.py
Konfigurasi runtime client chat TCP.
"""

from bersama.konstanta_jaringan import (
    SERVER_HOST,
    PORT_SERVER,
    WAKTU_TIMEOUT_SOCKET,
)

# Client HARUS connect ke alamat spesifik (bukan 0.0.0.0)
CLIENT_SERVER_HOST = "127.0.0.1"
CLIENT_SERVER_PORT = PORT_SERVER

CLIENT_TIMEOUT = WAKTU_TIMEOUT_SOCKET

MODE_AUTO_RECONNECT = False
