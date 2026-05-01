from __future__ import annotations
import io
import re
import zipfile
from dataclasses import dataclass


@dataclass
class ZipEntry:
    raw_name: str
    decoded_path: str
    is_dir: bool
    size_bytes: int


def decode_zip_name(name: str) -> str:
    def repl(m: re.Match[str]) -> str:
        return chr(int(m.group(1), 16))
    return re.sub(r"#U([0-9a-fA-F]{4})", repl, name)


class ZipLoader:
    def list_entries_from_bytes(self, data: bytes) -> list[ZipEntry]:
        entries: list[ZipEntry] = []
        with zipfile.ZipFile(io.BytesIO(data), "r") as zf:
            for info in zf.infolist():
                decoded = decode_zip_name(info.filename)
                entries.append(ZipEntry(
                    raw_name=info.filename,
                    decoded_path=decoded,
                    is_dir=info.is_dir() or decoded.endswith('/'),
                    size_bytes=info.file_size,
                ))
        return entries
