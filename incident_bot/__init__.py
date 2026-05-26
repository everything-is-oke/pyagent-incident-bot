"""Incident response automation that creates tickets, pages on-call, gathers diagnostics, and generates post-mortem templates"""

from .core import IncidentBot

__all__ = ["IncidentBot"]
__version__ = "1.0.0"
