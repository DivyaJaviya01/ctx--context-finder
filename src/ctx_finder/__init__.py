"""Context Finder: find the right code context before asking AI to write code."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("ctx-finder")
except PackageNotFoundError:  # running from a source checkout without install
    __version__ = "0.0.0+unknown"
