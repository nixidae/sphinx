from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Callable


type Handler = Callable[[int], str]
"""This is PEP695 type alias of a name imported only for type checking."""
