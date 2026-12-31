"""
core - shared async scanning framework for the recon/exploit toolkit.

Public surface:
    from core import Engine, EngineConfig, Response
    from core import Finding, Severity, Reporter
    from core.cli import base_parser, load_targets, engine_from_args
"""

from .findings import Finding, Severity, Reporter          # noqa: F401


# The engine needs httpx; load it only when something asks for it, so tools
# that just use findings (like recon/secretscan.py) work without httpx.
def __getattr__(name):
    if name in ("Engine", "EngineConfig", "Response"):
        from . import engine
        return getattr(engine, name)
    raise AttributeError(f"module 'core' has no attribute {name!r}")

__all__ = [
    "Engine", "EngineConfig", "Response",
    "Finding", "Severity", "Reporter",
]
