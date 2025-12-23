"""
konstanta_jaringan.py

Konstanta jaringan bersama untuk server dan client
aplikasi chat TCP socket.
"""

# Alamat dan port server
SERVER_HOST = "0.0.0.0"
PORT_SERVER = 5000

UKURAN_BUFFER = 4096
ENCODING_TEKSTUAL = "utf-8"
WAKTU_TIMEOUT_SOCKET = None

PANJANG_MAKSIMUM_USERNAME = 20
PANJANG_MAKSIMUM_PESAN = 500
MAKSIMUM_ANTRIAN_KONEKSI = 10
