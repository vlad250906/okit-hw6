"""Только для Vulture при анализе tests/, без импорта кода тестов."""

from unittest.mock import Mock
from tests.ru.hse.client.TestServerClientSystem import TestServerClientSystem

Mock.return_value
Mock.side_effect
TestServerClientSystem.server_for_tests
