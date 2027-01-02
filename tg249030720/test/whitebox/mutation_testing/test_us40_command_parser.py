#  This file was automatically generated using Pynguin.
# US40 - Short commands
# White-box technique: Mutation Testing

import pytest
import sys
import source.command_parser

command_parser_ = sys.modules["source.command_parser"]


def test_0():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]


def test_1():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()


def test_2():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()


def test_3():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()


def test_4():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()


def test_5():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()


def test_6():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()


def test_7():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()


def test_8():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()


def test_9():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()


def test_10():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()


def test_11():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()


def test_12():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()


@pytest.mark.xfail(strict=True)
def test_13():
    command_parser_.CommandParser.parse_command(text=-2711.3)


@pytest.mark.xfail(strict=True)
def test_14():
    command_parser_.CommandParser.parse_command(
        text={"From date cannot be after the to date": True, "Tag added: ": 0}
    )


@pytest.mark.xfail(strict=True)
def test_15():
    var_0 = dict
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser.parse_command(text=var_0)


def test_16():
    with pytest.raises(ValueError):
        command_parser_.CommandParser.parse_command(text=":).AUb")


@pytest.mark.xfail(strict=True)
def test_17():
    var_0 = lambda *args, **kwargs: True
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser.parse_command(text=var_0)


@pytest.mark.xfail(strict=True)
def test_18():
    command_parser_.CommandParser.parse_command(text=3360.42)


@pytest.mark.xfail(strict=True)
def test_19():
    var_0 = lambda *args, **kwargs: -104
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser.parse_command(text=var_0)


@pytest.mark.xfail(strict=True)
def test_20():
    var_0 = abs
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser.parse_command(text=var_0)


@pytest.mark.xfail(strict=True)
def test_21():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser.parse_command(text=-823.47)


@pytest.mark.xfail(strict=True)
def test_22():
    command_parser_.CommandParser.parse_command(text=-2112)


@pytest.mark.xfail(strict=True)
def test_23():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()
    var_2 = command_parser_.CommandParser()
    var_2.parse_command(text=[])


def test_24():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    var_1 = command_parser_.CommandParser()
    command_parser_.CommandParser()
    with pytest.raises(ValueError):
        var_1.parse_command(text=None)


@pytest.mark.xfail(strict=True)
def test_25():
    command_parser_.CommandParser.parse_command(text=complex(-2516.64556, 1785.0))


@pytest.mark.xfail(strict=True)
def test_26():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser.parse_command(text=-2945.25)


def test_27():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    with pytest.raises(ValueError):
        command_parser_.CommandParser.parse_command(text=",:).AUb,:).AUb")


@pytest.mark.xfail(strict=True)
def test_28():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    var_1 = command_parser_.CommandParser()
    var_2 = float
    var_1.parse_command(text=var_2)


@pytest.mark.xfail(strict=True)
def test_29():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    var_7 = command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    var_7.parse_command(text=var_7)


@pytest.mark.xfail(strict=True)
def test_30():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    var_5 = command_parser_.CommandParser()
    var_6 = command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    var_6.parse_command(text=var_5)


@pytest.mark.xfail(strict=True)
def test_31():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    var_3 = command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    var_6 = command_parser_.CommandParser()
    var_6.parse_command(text=var_3)


def test_32():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    with pytest.raises(ValueError):
        command_parser_.CommandParser.parse_command(text=None)


@pytest.mark.xfail(strict=True)
def test_33():
    command_parser_.CommandParser()
    assert command_parser_.COMMANDS == ["help", "exit", "view", "close", "assign"]
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    command_parser_.CommandParser()
    var_9 = command_parser_.CommandParser()
    command_parser_.CommandParser.parse_command(text=var_9)
