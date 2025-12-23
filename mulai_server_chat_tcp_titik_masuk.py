"""
mulai_server_chat_tcp_titik_masuk.py

File ini merupakan TITIK MASUK (entry point)
untuk menjalankan SERVER aplikasi chat TCP.

Tugas file ini:
- Memanggil fungsi utama server
- Tidak berisi logika bisnis
"""

from server.aplikasi_utama_server import jalankan_server

if __name__ == "__main__":
    jalankan_server()
