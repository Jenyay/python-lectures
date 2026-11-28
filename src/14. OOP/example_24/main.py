from datetime import datetime

from attachment import Image, Music, Video
from post import Post
from user import User

if __name__ == "__main__":
    user = User("admin", "Пётр", "Баранкин")

    post1 = Post(
        user,
        "Первый пост: как устроено наследование в Python",
        datetime(2026, 11, 28, 10, 0),
        "Знакомство с ООП",
        [Image("cat.png")],
    )
    post1.add_attachment(Video("oop.mp4"))
    print(post1.format())

    print()
    post2 = Post(
        user,
        "Второй пост: композиция вместо наследования",
        datetime(2026, 11, 28, 12, 0),
        "Пост с вложениями",
        [Image("diagram.png"), Music("theme.mp3")],
    )
    print(post2.format())
