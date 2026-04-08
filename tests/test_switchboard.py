import pytest

from app.switchboard import Switchboard
from app.users import ForeignUser, LocalUser


def test_register_call_creates_local_and_foreign_users() -> None:
    switchboard = Switchboard()

    active_call = switchboard.register_call(
        "1,Ivan Ivanov,+79990000000,2,John Smith,+15551234567"
    )

    assert isinstance(active_call.caller, LocalUser)
    assert isinstance(active_call.receiver, ForeignUser)
    assert active_call.caller.id == 1
    assert active_call.receiver.id == 2


def test_register_call_counts_active_calls() -> None:
    switchboard = Switchboard()

    switchboard.register_call(
        "1,Ivan Ivanov,+79990000000,2,Petr Petrov,+78880000000"
    )
    switchboard.register_call(
        "3,John Smith,+15551234567,4,Jane Doe,+33123456789"
    )

    assert switchboard.get_active_calls_count() == 2


def test_register_call_counts_calls_between_local_and_foreign_users() -> None:
    switchboard = Switchboard()

    switchboard.register_call(
        "1,Ivan Ivanov,+79990000000,2,John Smith,+15551234567"
    )
    switchboard.register_call(
        "3,Petr Petrov,+78880000000,4,Maria Petrova,+79991112233"
    )
    switchboard.register_call(
        "5,Jane Doe,+33123456789,6,Alex Doe,+442012345678"
    )

    assert switchboard.get_active_calls_count() == 3
    assert switchboard.get_cross_border_calls_count() == 1

def test_register_call_creates_two_local_users() -> None:
    switchboard = Switchboard()

    active_call = switchboard.register_call(
        "1,Иван Иванов,+71234567890,2,Пётр Петров,+71234567891"
    )

    assert isinstance(active_call.caller, LocalUser)
    assert isinstance(active_call.receiver, LocalUser)


def test_register_call_creates_two_foreign_users() -> None:
    switchboard = Switchboard()

    active_call = switchboard.register_call(
        "1,Иван Иванов,+11234567890,2,Пётр Петров,+61234567891"
    )

    assert isinstance(active_call.caller, ForeignUser)
    assert isinstance(active_call.receiver, ForeignUser)


def test_is_cross_border_true() -> None:
    switchboard = Switchboard()

    active_call = switchboard.register_call(
        "1,Иван Иванов,+71234567890,2,Пётр Петров,+11234567891"
    )

    assert active_call.is_cross_border is True

def test_register_call_invalid_format_raises_value_error() -> None:
    switchboard = Switchboard()

    with pytest.raises(ValueError, match="Incorrect format"):
        switchboard.register_call("1,Иван,+71234567890,2,Пётр")

def test_register_call_invalid_phone_raises_value_error() -> None:
    switchboard = Switchboard()

    with pytest.raises(ValueError, match="Incorrect phone number"):
        switchboard.register_call(
            "1,Иван Иванов,71234567890,2,Пётр Петров,+71234567891"
        )

def test_register_call_invalid_id_raises_value_error() -> None:
    switchboard = Switchboard()

    with pytest.raises(ValueError, match="ID must be an integer"):
        switchboard.register_call(
            "id,Иван Иванов,+71234567890,2,Пётр Петров,+71234567891"
        )

def test_register_call_user_fullname_and_phone() -> None:
    switchboard = Switchboard()

    active_call = switchboard.register_call(
        "10,Иван Иванов,+71234567890,2,Пётр Петров,+71234567891"
    )

    assert active_call.caller.fullname == "Иван Иванов"
    assert active_call.caller.phone == "+71234567890"
    assert active_call.receiver.fullname == "Пётр Петров"
    assert active_call.receiver.phone == "+71234567891"

def test_multiple_cross_border_calls() -> None:
    switchboard = Switchboard()

    switchboard.register_call("1,Иван Иванов,+71234567890,2,Пётр Петров,+21234567891")
    switchboard.register_call("3,Иван Иванов,+71234567892,4,Пётр Петров,+11234567898")
    switchboard.register_call("4,Иван Иванов,+61234567890,5,Пётр Петров,+71234567891")

    assert switchboard.get_cross_border_calls_count() == 3

def test_register_call_self_call_raises_value_error() -> None:
    switchboard = Switchboard()

    with pytest.raises(ValueError, match="Caller and receiver cannot be the same"):
        switchboard.register_call(
            "10,Иван Иванов,+71234567891,2,Пётр Петров,+71234567891"
        )

def test_register_call_invalid_fullname_raises_value_error() -> None:
    switchboard = Switchboard()

    with pytest.raises(ValueError, match="User fullname must contain first and last name"):
        switchboard.register_call(
            "1,Иван,+79990000000,2,Пётр Петров,+78880000000"
        )
