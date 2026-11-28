from datetime import date


class User:
    def __init__(
        self,
        username: str,
        first_name: str | None = None,
        last_name: str | None = None,
        birth_date: date | None = None,
        rating: int = 0,
    ) -> None:
        self._username = username
        self._first_name = first_name
        self._last_name = last_name
        self._birth_date = birth_date
        self._rating = rating

    @property
    def username(self) -> str:
        return self._username

    @property
    def first_name(self) -> str | None:
        return self._first_name

    @first_name.setter
    def first_name(self, value: str | None) -> None:
        self._first_name = value
        self.save()

    @property
    def last_name(self) -> str | None:
        return self._last_name

    @last_name.setter
    def last_name(self, value: str | None) -> None:
        self._last_name = value
        self.save()

    @property
    def birth_date(self) -> date | None:
        return self._birth_date

    @birth_date.setter
    def birth_date(self, value: date | None) -> None:
        self._birth_date = value
        self.save()

    @property
    def rating(self) -> int:
        return self._rating

    def rating_increment(self) -> int:
        self._rating += 1
        self.save()
        return self._rating

    def rating_decrement(self) -> int:
        self._rating -= 1
        self.save()
        return self._rating

    def save(self):
        print("Экземпляр класса User сохранен в базе данных")
