from security_utils import validate_password

def test_valid_password():
    assert validate_password("Super_User_2026") is True

def test_short_password():
    assert validate_password("Ab1iud") is False

def test_no_digits_password():
    assert validate_password("OnlyLetters") is False

def test_forbidden_word_admin():
    assert validate_password("Admin12345") is False
    assert validate_password("root_admin_pass") is False
