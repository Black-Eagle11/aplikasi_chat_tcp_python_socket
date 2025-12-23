"""
inisialisasi_socket_server.py
Inisialisasi socket TCP server.
"""

import socket

from server.konfigurasi_server import (
    SERVER_HOST,
    SERVER_PORT,
    SERVER_BACKLOG,
    SERVER_TIMEOUT,
)


def buat_socket_server() -> socket.socket:
    socket_server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket_server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    if SERVER_TIMEOUT is not None:
        socket_server.settimeout(SERVER_TIMEOUT)

    socket_server.bind((SERVER_HOST, SERVER_PORT))
    socket_server.listen(SERVER_BACKLOG)
    return socket_server
