from re import compile

PHONE_PATTERN = compile(r'^\+\d{5,15}$')

def convert_id_to_int(id: str) -> int:
    try:
        return int(id)
    except ValueError:
        raise ValueError("ID must be an integer")

def is_correct_phone(phone: str) -> bool:
    return bool(PHONE_PATTERN.match(phone))

def is_full_name(name: str) -> bool:
    return len(name.split()) >= 2