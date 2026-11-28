class Vector2D:
    """Класс вектора на плоскости"""

    def __init__(self, x1: float, y1: float, x2: float, y2: float) -> None:
        self.p1 = (x1, y1)
        self.p2 = (x2, y2)

    def __str__(self) -> str:
        return f"{self.p1} -> {self.p2}"
