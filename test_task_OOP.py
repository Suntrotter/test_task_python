import math
from abc import ABC, abstractmethod


def parse_line(line: str) -> dict:
    tokens = line.split()
    if not tokens:
        return {}

    shape = tokens[0].lower()
    data = {"shape": shape}

    i = 1
    while i < len(tokens):
        key = tokens[i].lower().replace("_", "").replace("-", "")
        i += 1

        if key in ("topright", "bottomleft", "center"):
            x = float(tokens[i]); y = float(tokens[i + 1])
            data[key] = (x, y)
            i += 2

        elif key in ("side", "radius"):
            value = float(tokens[i])
            data[key] = value
            i += 1

        else:
            raise ValueError(f"Unknown keyword '{tokens[i-1]}' in line: {line.strip()}")

    return data


class Shape(ABC):
    @abstractmethod
    def perimeter(self) -> float: ...

    @abstractmethod
    def area(self) -> float: ...


class Square(Shape):
    def __init__(self, side: float):
        self.side = side

    def perimeter(self):
        return 4 * self.side

    def area(self):
        return self.side ** 2


class Rectangle(Shape):
    def __init__(self, topright: tuple[float, float], bottomleft: tuple[float, float]):
        self.topright = topright
        self.bottomleft = bottomleft

    def perimeter(self) -> float:
        width = abs(self.topright[0] - self.bottomleft[0])
        height = abs(self.topright[1] - self.bottomleft[1])
        return 2 * (width + height)

    def area(self) -> float:
        width = abs(self.topright[0] - self.bottomleft[0])
        height = abs(self.topright[1] - self.bottomleft[1])
        return width * height


class Circle(Shape):
    def __init__(self, center: tuple[float, float], radius: float):
        self.center = center
        self.radius = radius

    def perimeter(self) -> float:
        return 2 * math.pi * self.radius

    def area(self) -> float:
        return math.pi * (self.radius ** 2)


def make_shape(data: dict) -> Shape:
    t = data["shape"]
    if t == "square":
        return Square(side=data["side"])
    if t == "rectangle":
        return Rectangle(topright=data["topright"], bottomleft=data["bottomleft"])
    if t == "circle":
        return Circle(center=data["center"], radius=data["radius"])
    raise ValueError(f"Unknown shape: {t}")


def main():
    input_path = "C:/Users/user/Desktop/Input.txt"
    output_path = "C:/Users/user/Desktop/Output.txt"

    with open(input_path, "r", encoding="utf-8") as fin, open(output_path, "w", encoding="utf-8") as fout:
        for lineno, line in enumerate(fin, start=1):
            if not line.strip():
                continue
            try:
                data = parse_line(line)
                shape_obj = make_shape(data)

                a = shape_obj.area()
                p = shape_obj.perimeter()

                fout.write(f"{data['shape'].capitalize()}  Perimeter {p:.3f} Area {a:.3f}\n")
            except Exception as e:
                fout.write(f"{lineno}. ERROR: {e}\n")


if __name__ == "__main__":
    main()
