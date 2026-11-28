from abc import ABC, abstractmethod


class Attachment(ABC):
    @abstractmethod
    def save(self):
        ...

    @abstractmethod
    def format(self) -> str:
        ...

    @abstractmethod
    def url(self) -> str:
        ...


class Image(Attachment):
    def __init__(self, url):
        self._url = url

    def save(self):
        print("Изображение сохранено в базе данных")

    def format(self) -> str:
        return f'<img src="{self._url}">'

    def url(self) -> str:
        return self._url


class Video(Attachment):
    def __init__(self, url):
        self._url = url

    def save(self):
        print("Видео сохранено в базе данных")

    def format(self) -> str:
        return f'<video src="{self._url}"></video>'

    def url(self) -> str:
        return self._url


class Music(Attachment):
    def __init__(self, url):
        self._url = url

    def save(self):
        print("Музыка сохранена в базе данных")

    def format(self) -> str:
        return f'<audio src="{self._url}"></audio>'

    def url(self) -> str:
        return self._url
