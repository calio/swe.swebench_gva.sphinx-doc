class Foo:
    """docstring"""

    @property
    def prop(self) -> int:
        """docstring"""

    @classmethod
    @property
    def classprop(cls) -> str:
        """docstring for class property"""
        return "class property"
