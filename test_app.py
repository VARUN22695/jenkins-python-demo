from app import reverse_string

def test_reverse_normal():
    assert reverse_string("abc") == "cba"

def test_reverse_empty():
    assert reverse_string("") == ""

def test_reverse_palindrome():
    assert reverse_string("madam") == "madam"

