from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class Member:
    id: Optional[int]
    name: str
    fc_group: str
    favorite_artist: str = ""
    member_number: str = ""
    email: str = ""
    password: str = ""
    phone: str = ""
    address: str = ""
    birthday: Optional[date] = None
    join_date: Optional[date] = None
    renewal_date: Optional[date] = None
    memo: str = ""
