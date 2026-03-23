"""hello.py 테스트."""

from __future__ import annotations

import pytest

from lib.hello import hello


class TestHello:
    def test_기본_반환값(self) -> None:
        """hello() should return 'Hello, World!' by default."""
        assert hello() == "Hello, World!"

    def test_이름_지정(self) -> None:
        """hello(name) should return 'Hello, {name}!'."""
        assert hello("Alice") == "Hello, Alice!"
        assert hello("Bob") == "Hello, Bob!"

    def test_빈_문자열_입력(self) -> None:
        """hello('') should handle empty string gracefully."""
        assert hello("") == "Hello, !"

    def test_유니코드_이름(self) -> None:
        """hello() should handle unicode names."""
        assert hello("세계") == "Hello, 세계!"
