"""Use the private `travel_core` package when it is installed.

The prompts and scoring in this repository are a simple demo version. Each of those modules ends with
`globals().update(private_core("name"))`, which replaces it with the private one.
`TRAVEL_CORE=demo` keeps the demo version even when the package is installed.
"""
import os
from importlib import import_module


def private_core(module: str) -> dict:
    """The public names of `travel_core.<module>`, or nothing when the package is not installed."""
    if os.getenv("TRAVEL_CORE") == "demo":
        return {}
    try:
        core = import_module(f"travel_core.{module}")
    except ModuleNotFoundError as error:
        if error.name != "travel_core":
            raise  # The package is there but broken: do not fall back silently.
        return {}
    return {name: value for name, value in vars(core).items() if not name.startswith("_")}
