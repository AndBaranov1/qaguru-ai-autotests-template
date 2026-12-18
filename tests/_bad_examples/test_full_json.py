"""Нарушение ADR-0005: тело ответа сравнивается целиком с фиксированным словарем."""
from unittest.mock import Mock

import allure
import pytest


# expect: T015
@allure.title("Вход: пароль из 8 символов - статус ok")
@pytest.mark.req("BS-12")
def test_full_json_comparison():
    response = Mock(status_code=200)
    response.json.return_value = {"status": "ok", "username": "autotest"}
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
