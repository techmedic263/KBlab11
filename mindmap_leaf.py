class MindMapLeaf:
    # Step 1: __init__ method
    def __init__(self, name, shape):
        self.name = name
        self.shape = shape

    # Step 2: __str__ method
    def __str__(self):
        shape_representation = self.get_shape_representation()
        return shape_representation.format(self.name)

    # Step 3: display method
    def display(self, indent=0):
        print(" " * indent + str(self))

    # Step 4: get_shape_representation method
    def get_shape_representation(self):
        shapes = {
            "circle": "(({}))",
            "oval": "({})",
            "square": "[{}]",
            "cloud": "){}(",
            "hexagon": "{{{{{}}}}}",
            "bang": ")){}(("
        }
        return shapes.get(self.shape, "{}")
