"""MCP server exposing the IAR C-SPY debugger to AI assistants.

Built on the :mod:`iar_cspy` Python API; run it with ``iar-cspy-mcp`` or
``python -m iar_cspy_mcp``.
"""

from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as _version

try:
    __version__ = _version("iar-cspy-mcp")
except PackageNotFoundError:  # running from a source tree that is not installed
    __version__ = "0.0.0+unknown"
