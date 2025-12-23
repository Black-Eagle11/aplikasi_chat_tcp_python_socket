"""
spesifikasi_protokol_chat.py

Spesifikasi format pesan chat TCP socket.
"""

# Tipe pesan
TIPE_PESAN_JOIN = "JOIN"
TIPE_PESAN_CHAT = "CHAT"
TIPE_PESAN_LEAVE = "LEAVE"
TIPE_PESAN_SYSTEM = "SYSTEM"

# Kunci pesan
KUNCI_TIPE_PESAN = "type"
KUNCI_USERNAME = "username"
KUNCI_ISI_PESAN = "message"
KUNCI_WAKTU = "timestamp"

# Struktur standar pesan
STRUKTUR_PESAN_STANDAR = {
    KUNCI_TIPE_PESAN: None,
    KUNCI_USERNAME: None,
    KUNCI_ISI_PESAN: None,
    KUNCI_WAKTU: None,
}

# Tipe pesan valid
DAFTAR_TIPE_PESAN_VALID = {
    TIPE_PESAN_JOIN,
    TIPE_PESAN_CHAT,
    TIPE_PESAN_LEAVE,
    TIPE_PESAN_SYSTEM,
}
