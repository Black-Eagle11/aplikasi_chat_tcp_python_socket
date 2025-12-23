import socket
from typing import Dict, Any

from bersama.konstanta_jaringan import UKURAN_BUFFER, ENCODING_TEKSTUAL
from bersama.pengodean_dan_penguraian_pesan import decode_pesan
from bersama.spesifikasi_protokol_chat import (
    KUNCI_TIPE_PESAN,
    KUNCI_USERNAME,
    KUNCI_ISI_PESAN,
    KUNCI_WAKTU,
)


def loop_penerima_pesan(
    socket_client: socket.socket,
    fungsi_tampil_pesan,
) -> None:
    buffer = ""

    try:
        while True:
            data = socket_client.recv(UKURAN_BUFFER)
            if not data:
                break

            buffer += data.decode(ENCODING_TEKSTUAL)

            while "\n" in buffer:
                satu_pesan, buffer = buffer.split("\n", 1)
                if not satu_pesan.strip():
                    continue

                pesan: Dict[str, Any] = decode_pesan(
                    satu_pesan.encode(ENCODING_TEKSTUAL)
                )
                if not pesan:
                    continue

                fungsi_tampil_pesan(
                    pesan.get(KUNCI_TIPE_PESAN),
                    pesan.get(KUNCI_USERNAME),
                    pesan.get(KUNCI_ISI_PESAN),
                    pesan.get(KUNCI_WAKTU),
                )

    except (ConnectionResetError, ConnectionAbortedError, OSError):
        pass
