from __future__ import annotations
import hashlib


def stable_id(prefix: str, value: str, n: int = 12) -> str:
    h = hashlib.sha1(value.encode("utf-8")).hexdigest()[:n]
    return f"{prefix}_{h}"


class FileRegistry:
    def make_file_id(self, decoded_path: str) -> str:
        return stable_id("file", decoded_path)

    def make_batch_id(self, source_name: str) -> str:
        return stable_id("batch", source_name)
