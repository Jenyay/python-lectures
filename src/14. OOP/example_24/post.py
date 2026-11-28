from datetime import datetime

from attachment import Attachment
from user import User


class Post:
    def __init__(
        self,
        author: User,
        content: str,
        date: datetime,
        title: str = "",
        attachments: list[Attachment] | None = None,
    ) -> None:
        self._author = author
        self._content = content
        self._date = date
        self._title = title
        self._attachments = [] if attachments is None else attachments
        self.save()

    @property
    def author(self) -> User:
        return self._author

    @property
    def content(self) -> str:
        return self._content

    @content.setter
    def content(self, value: str) -> None:
        self._content = value
        self.save()

    @property
    def date(self) -> datetime:
        return self._date

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        self._title = value
        self.save()

    @property
    def attachments(self) -> list[Attachment]:
        return self._attachments

    def add_attachment(self, attachment: Attachment) -> None:
        print(f"Добавлено вложение: {attachment.url()}")
        self._attachments.append(attachment)
        self.save()

    def remove_attachment(self, index: int) -> Attachment:
        removed = self._attachments.pop(index)
        self.save()
        return removed

    def format(self) -> str:
        parts = []
        if self._title:
            parts.append(f"<h1>{self._title}</h1>")
        parts.append(f"<p>{self._content}</p>")
        parts += [attachment.format() for attachment in self._attachments]
        return "\n".join(parts)

    def save(self):
        print("Пост сохранен в базе данных")
