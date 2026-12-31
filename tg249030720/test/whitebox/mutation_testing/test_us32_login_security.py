#  This file was automatically generated using Pynguin.
# US32 - Change password
# White-box technique: Mutation Testing

import pytest
import sys
import source.login_security

login_security_ = sys.modules["source.login_security"]


def test_0():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"


def test_1():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()


def test_2():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()


def test_3():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()


def test_4():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()


@pytest.mark.xfail(strict=True)
def test_5():
    login_security_.LoginSecurity.login(
        users={
            "Explain the replacement": 4924,
            "Username already exists": "Y*cJTE;>q)",
        },
        username=-3135.66,
        password=b"\xb5\xd3\xc8\xab\xa0\x00\x9c~\xd3\xdeU>\xba",
    )


def test_6():
    var_0 = repr
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    with pytest.raises(ValueError):
        login_security_.LoginSecurity.change_password(
            users=(
                530.57,
                "US36 - As a developer, I want to save my search filters so that I\n        can rerun common searches quickly.",
            ),
            acting_user=b"\xe0&\xec\t\xd7",
            target_username=var_0,
            current_password={
                "Only an active admin can create users": -1708.02,
                "BUG-": 4567.39,
                "reopen bug": True,
            },
            new_password={},
            confirm_password=var_0,
        )


@pytest.mark.xfail(strict=True)
def test_7():
    var_0 = complex
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.change_password(
        users=None,
        acting_user=var_0,
        target_username=var_0,
        current_password=-107.41,
        new_password=var_0,
        confirm_password=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_8():
    var_0 = object
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.change_password(
        users=-823.47,
        acting_user=None,
        target_username="J;A]J.><g|DN\tR@",
        current_password=var_0,
        new_password=var_0,
        confirm_password=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_9():
    login_security_.LoginSecurity.login(users=False, username=set(), password=[])


@pytest.mark.xfail(strict=True)
def test_10():
    var_0 = bool
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.hash_password(password=var_0)


@pytest.mark.xfail(strict=True)
def test_11():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    var_1 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_3 = lambda *args, **kwargs: "Bug must be assigned before it is startedarchive"
    login_security_.LoginSecurity.login(users=var_3, username=[], password=var_1)


@pytest.mark.xfail(strict=True)
def test_12():
    var_0 = float
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.change_password(
        users=var_0,
        acting_user=var_0,
        target_username=var_0,
        current_password=var_0,
        new_password=var_0,
        confirm_password=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_13():
    var_0 = int
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    var_1 = bytes
    login_security_.LoginSecurity.change_password(
        users={},
        acting_user=-2111.66,
        target_username={},
        current_password=var_0,
        new_password=set(),
        confirm_password=var_1,
    )


@pytest.mark.xfail(strict=True)
def test_14():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    login_security_.LoginSecurity.hash_password(password=None)


def test_15():
    var_0 = login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    with pytest.raises(ValueError):
        var_0.change_password(
            users={},
            acting_user=[0],
            target_username=var_0,
            current_password=[],
            new_password=1152.9,
            confirm_password=var_0,
        )


@pytest.mark.xfail(strict=True)
def test_16():
    var_0 = int
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.change_password(
        users=-389,
        acting_user=[
            -1673,
            "Action must be add or deleteaddUse a version such as 1.2 or 1.2.3",
            2446.82,
        ],
        target_username={},
        current_password="eiS+SadR8",
        new_password=var_0,
        confirm_password=None,
    )


@pytest.mark.xfail(strict=True)
def test_17():
    var_0 = login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_3 = dict
    var_0.hash_password(password=var_3)


@pytest.mark.xfail(strict=True)
def test_18():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    var_2 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity.hash_password(password=var_2)


@pytest.mark.xfail(strict=True)
def test_19():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_7 = bool
    login_security_.LoginSecurity.hash_password(password=var_7)


@pytest.mark.xfail(strict=True)
def test_20():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_5 = tuple
    login_security_.LoginSecurity.hash_password(password=var_5)


@pytest.mark.xfail(strict=True)
def test_21():
    var_0 = object
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity.login(users={}, username=True, password=var_0)


@pytest.mark.xfail(strict=True)
def test_22():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_5 = login_security_.LoginSecurity()
    login_security_.LoginSecurity.hash_password(password=var_5)


@pytest.mark.xfail(strict=True)
def test_23():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity.login(users=None, username=set(), password=True)


@pytest.mark.xfail(strict=True)
def test_24():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_4 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_8 = lambda *args, **kwargs: "f&v\rk8RBA%"
    var_4.hash_password(password=var_8)


@pytest.mark.xfail(strict=True)
def test_25():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_3 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity.hash_password(password=var_3)


@pytest.mark.xfail(strict=True)
def test_26():
    var_0 = login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_6 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_6.hash_password(password=var_0)


@pytest.mark.xfail(strict=True)
def test_27():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_10 = lambda *args, **kwargs: "~ti\n,AodT"
    login_security_.LoginSecurity.hash_password(password=var_10)


@pytest.mark.xfail(strict=True)
def test_28():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_8 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity.hash_password(password=var_8)


@pytest.mark.xfail(strict=True)
def test_29():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    var_2 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_6 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity.login(users=var_2, username=413.68, password=var_6)


@pytest.mark.xfail(strict=True)
def test_30():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_3 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_5 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_12 = hash
    var_3.login(users=[-2173.49], username=var_12, password=var_5)


@pytest.mark.xfail(strict=True)
def test_31():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_3 = login_security_.LoginSecurity()
    var_4 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_6 = lambda *args, **kwargs: "BUG-[0-9]+"
    var_4.change_password(
        users=var_3,
        acting_user=var_3,
        target_username=var_6,
        current_password=[],
        new_password=var_6,
        confirm_password=[],
    )


@pytest.mark.xfail(strict=True)
def test_32():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    var_1 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_4 = login_security_.LoginSecurity()
    var_5 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity.change_password(
        users=var_1,
        acting_user=var_4,
        target_username=var_5,
        current_password={},
        new_password=var_5,
        confirm_password=False,
    )


@pytest.mark.xfail(strict=True)
def test_33():
    var_0 = login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    var_1 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_5 = login_security_.LoginSecurity()
    var_6 = float
    var_0.change_password(
        users=-1760,
        acting_user={-235.34, "BN7q4E}\tvH", -795.54},
        target_username=var_1,
        current_password=var_5,
        new_password=var_6,
        confirm_password={"source@tester"},
    )


@pytest.mark.xfail(strict=True)
def test_34():
    login_security_.LoginSecurity()
    assert login_security_.MAX_ATTEMPTS == 3
    assert login_security_.LOGIN_ERROR == "Wrong username or password"
    login_security_.LoginSecurity()
    var_2 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_5 = login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    login_security_.LoginSecurity()
    var_17 = login_security_.LoginSecurity()
    var_18 = complex
    login_security_.LoginSecurity.change_password(
        users=var_2,
        acting_user=var_5,
        target_username=var_18,
        current_password=var_17,
        new_password=var_18,
        confirm_password=None,
    )
