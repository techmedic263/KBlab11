import os

class MindMapComposite:
    # Step 1: __init__ method
    def __init__(self, name, shape):
        self.name = name
        self.shape = shape
        self.children = []

    # Step 2: add and remove methods
    def add(self, child):
        self.children.append(child)

    def remove(self, child):
        self.children.remove(child)

    # Step 3: __str__ method
    def __str__(self):
        shape_representation = self.get_shape_representation()
        return shape_representation.format(self.name)

    # Step 4: display method
    def display(self, indent=0):
        print(" " * indent + str(self))
        for child in self.children:
            child.display(indent + 2)

    # Step 5: get_shape_representation method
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