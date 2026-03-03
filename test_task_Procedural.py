import math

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
            data[key] = float(tokens[i])
            i += 1
        else:
            raise ValueError(f"Unknown keyword '{tokens[i-1]}' in line: {line.strip()}")
    return data


def perimeter(shape_data: dict) -> float:
    t = shape_data["shape"]
    if t == "square":
        return 4 * shape_data["side"]
    if t == "rectangle":
        width = abs(shape_data["topright"][0] - shape_data["bottomleft"][0])
        height = abs(shape_data["topright"][1] - shape_data["bottomleft"][1])
        return 2 * (width + height)
    if t == "circle":
        return 2 * math.pi * shape_data["radius"]
    raise ValueError(f"Unknown shape: {t}")


def area(shape_data: dict) -> float:
    t = shape_data["shape"]
    if t == "square":
        return shape_data["side"] ** 2
    if t == "rectangle":
        width = abs(shape_data["topright"][0] - shape_data["bottomleft"][0])
        height = abs(shape_data["topright"][1] - shape_data["bottomleft"][1])
        return width * height
    if t == "circle":
        return math.pi * (shape_data["radius"] ** 2)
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
                p = perimeter(data)
                a = area(data)
                fout.write(f"{data['shape'].capitalize()}  Perimeter {p:.3f} Area {a:.3f}\n")
            except Exception as e:
                fout.write(f"{lineno}. ERROR: {e}\n")


if __name__ == "__main__":
    main()
