"""Phase (d): AI-ийн docstring-д дурдсан API-ууд бодитоор байгаа эсэхийг reflection-ээр шалгана.

Ажиллуулах:  pytest tests/ -v
"""
import importlib.util
import inspect
import pathlib
import builtins
import re

import pytest

import kitchen
from kitchen import InventoryManager

AI_FILE = pathlib.Path(__file__).parent.parent / "audit" / "ai_generated.py"
# AI-ийн бичсэн (илүү найдваргүй) нэрсийг ялгаж авах: методын нэр, Exception нэр
METHOD_RE = re.compile(r"\b([a-z_]+)\(\)|\b(\w+_\w+)(?=,| and|\s+for)")
ERROR_RE = re.compile(r"\b([A-Z]\w+Error)\b")


def _ai_text() -> str:
    return AI_FILE.read_text(encoding="utf-8")


def _ai_module():
    spec = importlib.util.spec_from_file_location("ai_generated", AI_FILE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.mark.xfail(strict=True, reason="AI хувилбарт hallucination байгаа — алдаа илрэх нь хүлээгдэж буй үр дүн")
def test_ai_documented_exceptions_exist():
    """AI-ийн дурдсан Error төрлүүд kitchen багцад бодитоор байх ёстой."""
    missing = sorted(n for n in set(ERROR_RE.findall(_ai_text())) if not hasattr(kitchen, n))
    assert not missing, f"AI-ийн зохиосон exception (ghost types): {missing}"


@pytest.mark.xfail(strict=True, reason="AI хувилбарт hallucination байгаа — алдаа илрэх нь хүлээгдэж буй үр дүн")
def test_ai_documented_methods_exist():
    """AI-ийн ``InventoryManager``-т оноосон методууд жинхэнэ класст байх ёстой."""
    ai_cls = _ai_module().InventoryManager
    ai_methods = {n for n, f in inspect.getmembers(ai_cls, inspect.isfunction) if not n.startswith("_")}
    real_methods = {n for n, f in inspect.getmembers(InventoryManager, inspect.isfunction)}
    ghosts = sorted(ai_methods - real_methods)
    assert not ghosts, f"AI-ийн зохиосон метод (ghost APIs): {ghosts}"


@pytest.mark.xfail(strict=True, reason="AI хувилбарт hallucination байгаа — алдаа илрэх нь хүлээгдэж буй үр дүн")
def test_ai_referenced_helpers_exist():
    """Docstring дотор дурдсан ``xxx()`` функцүүд (жишээ: notify_chef) бодитоор байх ёстой."""
    called = set(re.findall(r"\b([a-z_]{4,})\(\)", _ai_text()))
    missing = sorted(n for n in called if not hasattr(InventoryManager, n) and not hasattr(kitchen, n))
    assert not missing, f"Бодит кодод байхгүй дуудлага: {missing}"


def test_manual_docstrings_reference_only_real_symbols():
    """Бидний засварласан (manual) docstring ямар ч ghost API агуулаагүй байх ёстой."""
    src = pathlib.Path(kitchen.__file__).with_name("inventory.py").read_text(encoding="utf-8")
    for name in set(ERROR_RE.findall(src)):
        assert hasattr(kitchen, name) or hasattr(builtins, name), name
