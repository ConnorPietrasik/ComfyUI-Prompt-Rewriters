"""Top-level package for promptrewriters."""

__all__ = [
    "NODE_CLASS_MAPPINGS",
    "NODE_DISPLAY_NAME_MAPPINGS",
    "WEB_DIRECTORY",
]

__author__ = """Connor Pietrasik"""
__email__ = "connorgpietrasik@gmail.com"
__version__ = "0.0.1"

from .src.promptrewriters.nodes import NODE_CLASS_MAPPINGS
from .src.promptrewriters.nodes import NODE_DISPLAY_NAME_MAPPINGS

WEB_DIRECTORY = "./web"
