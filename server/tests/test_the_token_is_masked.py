"""The setup and reconfigure forms ask for the token in a password field.

Read from the source: Home Assistant is not installed for these tests. The
component sits beside server/ in the public layout and beside src/ here.
"""

from __future__ import annotations

import ast
from pathlib import Path

SOURCE = next(
    path
    for root in Path(__file__).resolve().parents[1:3]
    if (path := root / "custom_components" / "inkframe" / "config_flow.py").is_file()
).read_text()


def test_every_token_field_is_masked() -> None:
    validators = [
        ast.unparse(value)
        for node in ast.walk(ast.parse(SOURCE))
        if isinstance(node, ast.Dict)
        for key, value in zip(node.keys, node.values)
        if key is not None and "Required(CONF_TOKEN" in ast.unparse(key)
    ]
    assert validators == ["TOKEN_SELECTOR"] * 2
    assert "type=TextSelectorType.PASSWORD" in SOURCE
