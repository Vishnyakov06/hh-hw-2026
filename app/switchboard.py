from __future__ import annotations

from dataclasses import dataclass
from re import compile

from app.users.local_user import LocalUser
from app.users.foreign_user import ForeignUser
from app.users import User

LOCAL_PHONE_PREFIX = "+7"
PHONE_PATTERN = compile(r'^\+\d{5,15}$')

@dataclass(slots=True)
class ActiveCall:
    caller: User
    receiver: User

    @property
    def is_cross_border(self) -> bool:
        return type(self.caller) is not type(self.receiver)


class Switchboard:
    def __init__(self) -> None:
        self._active_calls: list[ActiveCall] = []
        self._cross_border_calls_count = 0
    def register_call(self, raw_call: str) -> ActiveCall:
        '''
        Метод должен принимать только 1 строку и возвращать класс ActiveCall.
        На входе строка должна быть вида "caller_id,caller_name,caller_phone,receiver_id,receiver_name,receiver_phone"

        Например: "1001,Иван Петров,+71234567890,1085,Адам Яковлев,+71255556666"
        '''
        caller_id, caller_name, caller_phone, \
            receiver_id, receiver_name, receiver_phone = self._extract_call_data(raw_call)

        if caller_phone == receiver_phone:
            raise ValueError("Caller and receiver cannot be the same")

        caller_user = self.make_user(id = caller_id, full_name = caller_name, phone = caller_phone)
        receiver_user = self.make_user(id = receiver_id, full_name = receiver_name, phone = receiver_phone)

        call  = ActiveCall(caller_user, receiver_user)
        self._active_calls.append(call)

        if call.is_cross_border:
            self._cross_border_calls_count += 1

        return call

    def get_active_calls_count(self) -> int:
        return len(self._active_calls)

    def get_cross_border_calls_count(self) -> int:
        return self._cross_border_calls_count

    def _extract_call_data(self,raw_call: str) -> tuple :
        call_data = [item.strip() for item in raw_call.split(',')]
        try:
            caller_id, caller_name, caller_phone, \
                receiver_id, receiver_name, receiver_phone = call_data
        except:
            raise ValueError("Incorrect format")
        return caller_id, caller_name, caller_phone, receiver_id, receiver_name, receiver_phone

    @staticmethod
    def make_user(id: str, full_name: str, phone: str) -> User:
        user_id = Switchboard.convert_id_to_int(id)

        if not Switchboard.is_correct_phone(phone):
            raise ValueError(f"Incorrect phone number {phone}")

        if phone.startswith(LOCAL_PHONE_PREFIX):
            return LocalUser(user_id, full_name, phone)
        return ForeignUser(user_id, full_name, phone)

    @staticmethod
    def convert_id_to_int(id: str) -> int:
        try:
            return int(id)
        except ValueError:
            raise ValueError("ID must be an integer")

    @staticmethod
    def is_correct_phone(phone: str) -> bool:
        return bool(PHONE_PATTERN.match(phone))

