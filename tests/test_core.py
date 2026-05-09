"""核心功能测试"""

import pytest
from geek_jokes_cli.core import get_joke
from geek_jokes_cli.utils import create_cowsay_box


def test_get_joke():
    """测试获取笑话"""
    joke = get_joke()
    assert isinstance(joke, str)
    assert len(joke) > 0


def test_get_joke_with_language():
    """测试指定语言获取笑话"""
    joke = get_joke(language="en")
    assert isinstance(joke, str)


def test_create_cowsay_box():
    """测试创建 cowsay 框"""
    text = "Test joke"
    result = create_cowsay_box(text)
    assert "Test joke" in result
    assert "^__^" in result
    assert "(oo)" in result
