import pytest
from security_utils import validate_password

def test_valifate_password_success():
    password = 'Super_User_2026'            # Arrange
    expected = True                         # Arrange
    result = validate_password(password)    # Act
    assert result == expected               # Assert

def test_validate_password_too_short():
    password = '1short1'
    expected = False
    result = validate_password(password)
    assert result == expected

def test_validate_password_only_letters():
    password = 'only_letters'
    expected = False
    result = validate_password(password)
    assert result == expected

def test_validate_password_frbd_wrd():
    password = 'root1_admin2_pass3'
    expected = False
    result = validate_password(password)
    assert result == expected