import hashlib
import math
import struct


def embed_text(text: str, dim: int = 1536) -> list[float]:
    """Deterministic local embedding when the embedding service is unavailable."""
    if not text:
        return [0.0] * dim

    digest = hashlib.sha256(text.encode("utf-8")).digest()
    vector: list[float] = []

    while len(vector) < dim:
        for i in range(0, len(digest), 4):
            chunk = digest[i : i + 4]
            if len(chunk) < 4:
                chunk = chunk.ljust(4, b"\0")
            value = struct.unpack(">I", chunk)[0]
            vector.append((value % 1000) / 1000.0)
            if len(vector) >= dim:
                break
        digest = hashlib.sha256(digest).digest()

    norm = math.sqrt(sum(v * v for v in vector)) or 1.0
    return [v / norm for v in vector]
