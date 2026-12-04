from app.shortcode import ALPHABET, generate_code


def test_generate_code():
    code = generate_code()

    assert len(code) == 7
    assert all(c in ALPHABET for c in code)


def test_generate_code_is_random():
    codes = {generate_code() for _ in range(1000)}
    assert len(codes) == 1000
