from app.services.embeddings import embed_text


def test_embed_text_is_deterministic():
    first = embed_text("IIT Madras computer science")
    second = embed_text("IIT Madras computer science")
    assert first == second
    assert len(first) == 1536


def test_embed_text_normalized():
    vector = embed_text("scholarship deadline")
    norm = sum(v * v for v in vector) ** 0.5
    assert 0.99 <= norm <= 1.01
