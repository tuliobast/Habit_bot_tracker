class Habit:
    def __init__(self, name: str, create: str, check: list[str]) -> None:
        self._name = name
        self._create = create
        self._check = check

    def check_today(self):
        ...    

    def made_today(self):
        ...

    def streak(self):
        ...


class User:
    def __init__(self, id:str, name: str, habits: dict[str, str]) -> None:
        self._id = id
        self._name = name
        self._habits = habits

    def add_habit(self, name: str):
        ...

    def delete_habit(self, name: str):
        ...

    def check(self, name: str):
        ...