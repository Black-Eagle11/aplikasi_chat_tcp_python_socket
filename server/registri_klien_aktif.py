"""
registri_klien_aktif.py
Registri client aktif server chat.
"""

import socket
import threading
from typing import Dict


_registri_client: Dict[socket.socket, str] = {}
_kunci_registri = threading.Lock()


def tambah_client(socket_client: socket.socket, username: str) -> None:
    with _kunci_registri:
        _registri_client[socket_client] = username


def hapus_client(socket_client: socket.socket) -> None:
    with _kunci_registri:
        _registri_client.pop(socket_client, None)


def ambil_semua_client() -> Dict[socket.socket, str]:
    with _kunci_registri:
        return dict(_registri_client)


def ambil_username(socket_client: socket.socket) -> str:
    with _kunci_registri:
        return _registri_client.get(socket_client, "")
