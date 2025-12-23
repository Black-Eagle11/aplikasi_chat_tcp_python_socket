"""
inisialisasi_socket_client.py
Inisialisasi socket TCP client.
"""

import socket

from client.konfigurasi_client import (
    CLIENT_SERVER_HOST,
    CLIENT_SERVER_PORT,
    CLIENT_TIMEOUT,
)


def buat_socket_client() -> socket.socket:
    socket_client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    if CLIENT_TIMEOUT is not None:
        socket_client.settimeout(CLIENT_TIMEOUT)

    socket_client.connect((CLIENT_SERVER_HOST, CLIENT_SERVER_PORT))
    return socket_client
