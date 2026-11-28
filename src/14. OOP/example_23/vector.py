from math import hypot, isclose
from typing import Self


class Vector2D:
    """Класс вектора на плоскости"""

    def __init__(self, x1: float, y1: float, x2: float, y2: float) -> None:
        self.p1 = (x1, y1)
        self.p2 = (x2, y2)

    def __str__(self) -> str:
        return f"{self.p1} -> {self.p2}"

    @property
    def coord(self) -> tuple[float, float]:
        return (self.p2[0] - self.p1[0], self.p2[1] - self.p1[1])

    def __abs__(self) -> float:
        return hypot(*self.coord)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector2D):
            return False
        self_coord = self.coord
        other_coord = other.coord
        return isclose(self_coord[0], other_coord[0]) and isclose(
            self_coord[1], other_coord[1]
        )

    def __add__(self, other: Self) -> Self:
        delta = other.coord
        x2 = self.p2[0] + delta[0]
        y2 = self.p2[1] + delta[1]
        return type(self)(self.p1[0], self.p1[1], x2, y2)

    def __sub__(self, other: Self) -> Self:
        delta = other.coord
        x2 = self.p2[0] - delta[0]
        y2 = self.p2[1] - delta[1]
        return type(self)(self.p1[0], self.p1[1], x2, y2)

    def __iadd__(self, other: Self) -> Self:
        delta = other.coord
        x2 = self.p2[0] + delta[0]
        y2 = self.p2[1] + delta[1]
        self.p2 = (x2, y2)
        return self

    def __isub__(self, other: Self) -> Self:
        delta = other.coord
        x2 = self.p2[0] - delta[0]
        y2 = self.p2[1] - delta[1]
        self.p2 = (x2, y2)
        return self

    def __mul__(self, n: float) -> Self:
        coord = self.coord
        x2 = self.p1[0] + n * coord[0]
        y2 = self.p1[1] + n * coord[1]
        return type(self)(self.p1[0], self.p1[1], x2, y2)

    def __rmul__(self, n: float) -> Self:
        return self.__mul__(n)

    def __imul__(self, n: float) -> Self:
        coord = self.coord
        x2 = self.p1[0] + n * coord[0]
        y2 = self.p1[1] + n * coord[1]
        self.p2 = (x2, y2)
        return self

    def __matmul__(self, other: Self) -> float:
        coord_self = self.coord
        coord_other = other.coord
        return coord_self[0] * coord_other[0] + coord_self[1] * coord_other[1]
