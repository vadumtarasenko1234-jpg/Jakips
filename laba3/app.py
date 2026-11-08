class Shape:
    def __init__(self, shape_type):
        self.shape_type = shape_type

    @property
    def get_angles(self):
        if self.shape_type == "triangle":
            return 3
        elif self.shape_type in ["square", "rectangle"]:
            return 4
        elif self.shape_type == "circle":
            return 0
        else:
            raise ValueError("Unknown shape type")

def main():  # pragma: no cover
    shape = Shape("triangle")
    print(f"Triangle has {shape.get_angles} angles")

if __name__ == "__main__":  # pragma: no cover
    main()