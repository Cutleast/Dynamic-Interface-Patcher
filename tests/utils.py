"""
Copyright (c) Cutleast
"""

from collections.abc import Callable
from typing import Any, Optional

from cutleast_core_lib.test.utils import Utils as BaseUtils


class Utils(BaseUtils):
    """
    Test utilities of the core library, extended by DIP's own needs.
    """

    @staticmethod
    def get_private_static_method[**P, R](
        class_: type, method_name: str, method_type: Callable[P, R]
    ) -> Callable[P, R]:
        """
        Gets a private static or class method from a class.
        **Note that the method's signature is not validated!**

        Args:
            class_ (type): The class to get the method from.
            method_name (str): The name of the method.
            method_type (Callable[P, R]):
                A method or function stub specifying the returned callable's signature.

        Raises:
            AttributeError: When the method is not found.
            TypeError: When the method is not callable.

        Returns:
            Callable[P, R]: The method.
        """

        method_name = f"_{class_.__name__}__{method_name}"

        if not hasattr(class_, method_name):
            raise AttributeError(f"Method {method_name!r} not found!")

        field: Optional[Any] = getattr(class_, method_name, None)

        if not callable(field):
            raise TypeError(f"{method_name!r} ({type(field)}) is not callable!")

        method: Callable[P, R] = field  # type: ignore

        return method
