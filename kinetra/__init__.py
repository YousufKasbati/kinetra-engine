
"""
Kinetra Engine
Free and open-source local-first AI video generation.
"""

__version__ = "0.1.0"

from .backends.local import LocalVideoBackend
from .backends.wan import WanModelRunner

__all__ = [
    "__version__",
    "LocalVideoBackend",
    "WanModelRunner",
]
