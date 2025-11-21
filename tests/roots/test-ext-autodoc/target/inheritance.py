class Base(object):
    def inheritedmeth(self):
        """Inherited function."""

    @classmethod
    def inheritedclassmeth(cls):
        """Inherited class method."""

    @staticmethod
    def inheritedstaticmeth(cls):
        """Inherited static method."""

    #: Inherited attribute
    inherited_attr = 1


class Derived(Base):
    def inheritedmeth(self):
        # no docstring here
        pass
