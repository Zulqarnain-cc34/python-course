import pytest

pytest_plugins = ["pytester"]

STUB_INPUT = "42"


@pytest.fixture(autouse=True)
def stub_input(monkeypatch):
    """Answer every input() call with "42" so doc examples never wait for a keyboard."""

    def fake_input(prompt=""):
        print(f"{prompt}{STUB_INPUT}")
        return STUB_INPUT

    monkeypatch.setattr("builtins.input", fake_input)
