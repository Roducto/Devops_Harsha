
from dataclasses import dataclass

@dataclass
class Employee:
    id: str
    first_name: str
    last_name: str
    email: str
    department: str
    joining_date: str
    is_active: bool

    @classmethod
    def from_dict(cls, d):
        return cls(**d)

    def to_dict(self):
        return self.__dict__
