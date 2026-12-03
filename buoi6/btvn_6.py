from abc import ABC, abstractmethod
import math


class Shape(ABC):  
    def __init__(self, size: float) :
        if size <= 0:
            raise ValueError("Kích thước phải lớn hơn 0.")
        self._size = size 

    @property
    def size(self) -> float:
        return self._size

    @abstractmethod
    def area(self) -> float:
        pass


class Square(Shape): 
    def __init__(self, side: float) :
        super().__init__(side)

    def area(self) -> float:
        return self._size * self._size


class Circle(Shape):
    def __init__(self, radius: float) :
        super().__init__(radius)

    def area(self) -> float:
        return math.pi * (self._size ** 2)


class Triangle(Shape):  
    def __init__(self, side: float) :
        super().__init__(side)

    def area(self) -> float:
        return (math.sqrt(3) / 4) * (self._size ** 2)


def total_area(shapes: list[Shape]) -> float:
    return sum(shape.area() for shape in shapes)


if __name__ == "__main__":
    print(Square(3).size)
    print(Square(3).area())
    print(f"{Circle(2).area():.2f}")
    print(f"{total_area([Square(3), Circle(2)]):.2f}")
    print(total_area([]))
    print(f"{total_area([Square(3), Circle(2), Triangle(2)]):.2f}")

    for invalid_call in (
        lambda: Shape(3),
        lambda: Circle(0),
        lambda: Square(-1),
    ):
        try:
            invalid_call()
        except (TypeError, ValueError) as exc:
            print(type(exc).__name__, "-", exc)
# 1. Trừu tượng: dùng ABC và phương thức trừu tượng làm khung chuẩn cho mọi hình
# 2. Đóng gói: dùng thuộc tính nội bộ _side thay vì truy cập tự do từ ngoài
# 3. Kế thừa: Triangle kế thừa thuộc tính và giao diện chung từ Shape
# 4. Đa hình: ghi đè area() riêng cho tam giác đều cùng tên gọi với lớp cha