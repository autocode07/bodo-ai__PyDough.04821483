"""
Definition of the PyDough type for an unknown type.
"""

__all__ = ["UnknownType"]


from .pydough_type import PyDoughType


class UnknownType(PyDoughType):
    """
    The PyDough type representing an unknown type.
    """

    def __init__(self):
        """TODO: Implement this function"""
        super().__init__()

    def __repr__(self):
        """TODO: Implement this function"""
        return "UnknownType()"

    @property
    def json_string(self) -> str:
        """TODO: Implement this function"""
        return "unknown"

    @staticmethod
    def parse_from_string(type_string: str) -> (PyDoughType | None):
        """TODO: Implement this function"""
        if type_string.lower() == "unknown":
            return UnknownType()
        return None
