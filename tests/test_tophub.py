from supawidow.tophub import normalize_tophub_input


def test_normalize_tophub_input_accepts_node():
    assert normalize_tophub_input("x9oz2O1oXb") == "https://tophub.today/n/x9oz2O1oXb"


def test_normalize_tophub_input_accepts_url():
    url = "https://tophub.today/n/x9oz2O1oXb"
    assert normalize_tophub_input(url) == url
