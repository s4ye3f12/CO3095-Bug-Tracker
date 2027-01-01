#  This file was automatically generated using Pynguin.
# US34 - Save and load data
# White-box technique: Mutation Testing

import pytest
import sys
import source.storage

storage_ = sys.modules["source.storage"]


def test_0():
    storage_.Storage()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]


def test_1():
    storage_.Storage()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage()


def test_2():
    storage_.Storage.empty_data()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]


def test_3():
    storage_.Storage.empty_data()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage.empty_data()


def test_4():
    storage_.Storage()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage()
    storage_.Storage()


def test_5():
    storage_.Storage()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()


def test_6():
    storage_.Storage.empty_data()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage.empty_data()
    storage_.Storage.empty_data()
    storage_.Storage()


def test_7():
    storage_.Storage.empty_data()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage.empty_data()


def test_8():
    storage_.Storage()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage.empty_data()
    storage_.Storage.empty_data()
    storage_.Storage.empty_data()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()


def test_9():
    storage_.Storage()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage.empty_data()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()


def test_10():
    storage_.Storage()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()


def test_11():
    storage_.Storage()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage.empty_data()
    storage_.Storage.empty_data()
    storage_.Storage.empty_data()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()


@pytest.mark.xfail(strict=True)
def test_12():
    storage_.Storage.make_backup(path=set(), text=complex(103.6459, -2840.78))


@pytest.mark.xfail(strict=True)
def test_13():
    storage_.Storage.make_backup(
        path='1b}P{\\=0;"Gv~F{8o', text=complex(-794.33854, 269.3471621)
    )


@pytest.mark.xfail(strict=True)
def test_14():
    storage_.Storage.save_data(data=1, path={})


@pytest.mark.xfail(strict=True)
def test_15():
    var_0 = lambda *args, **kwargs: 0
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage.load_data(path=var_0)


@pytest.mark.xfail(strict=True)
def test_16():
    var_0 = complex
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage.save_data(data=var_0, path=var_0)


def test_17():
    with pytest.raises(ValueError):
        storage_.Storage.load_data(path="pxJ~Y+l`]q\x0b7")


@pytest.mark.xfail(strict=True)
def test_18():
    var_0 = abs
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage.load_data(path=var_0)


@pytest.mark.xfail(strict=True)
def test_19():
    storage_.Storage.empty_data()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage()
    storage_.Storage()
    storage_.Storage.save_data(data=set(), path=())


@pytest.mark.xfail(strict=True)
def test_20():
    storage_.Storage.make_backup(path=[1835.49, 3, ':\n04"FDX6Ro)>a}g1'], text=2)


@pytest.mark.xfail(strict=True)
def test_21():
    var_0 = lambda *args, **kwargs: False
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage.make_backup(path="jz2", text=var_0)


@pytest.mark.xfail(strict=True)
def test_22():
    storage_.Storage.save_data(data=[], path=())


def test_23():
    storage_.Storage()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]


@pytest.mark.xfail(strict=True)
def test_24():
    storage_.Storage.save_data(data=-1914, path=set())


def test_25():
    storage_.Storage.empty_data()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage.empty_data()
    storage_.Storage.empty_data()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()


@pytest.mark.xfail(strict=True)
def test_26():
    storage_.Storage()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    var_7 = storage_.Storage
    storage_.Storage.load_data(path=var_7)


@pytest.mark.xfail(strict=True)
def test_27():
    storage_.Storage()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage()
    var_2 = storage_.Storage()
    storage_.Storage.make_backup(path="{\tEF4&iw:j", text=var_2)


@pytest.mark.xfail(strict=True)
def test_28():
    var_0 = hash
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage.make_backup(path=var_0, text={-2674.69, -41, "ZN:.t2[0 nC#+"})


@pytest.mark.xfail(strict=True)
def test_29():
    storage_.Storage.empty_data()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage.empty_data()
    storage_.Storage()
    storage_.Storage()
    var_4 = storage_.Storage()
    storage_.Storage.empty_data()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage.make_backup(path=-481, text=var_4)


def test_30():
    storage_.Storage()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage.empty_data()
    storage_.Storage.empty_data()


def test_31():
    storage_.Storage()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage()
    storage_.Storage()
    storage_.Storage.empty_data()
    storage_.Storage.empty_data()
    storage_.Storage()


@pytest.mark.xfail(strict=True)
def test_32():
    storage_.Storage.empty_data()
    assert storage_.REQUIRED_KEYS == ["users", "projects", "bugs"]
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage()
    storage_.Storage.empty_data()
    storage_.Storage.empty_data()
    storage_.Storage.load_data(path=None)
