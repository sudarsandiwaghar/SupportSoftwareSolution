"""
Data package initialization.
"""
from .company import COMPANY
from .industries import INDUSTRIES, INDUSTRIES_BY_SLUG, TOTAL_VERIFIED_CLIENTS

__all__ = ["COMPANY", "INDUSTRIES", "INDUSTRIES_BY_SLUG", "TOTAL_VERIFIED_CLIENTS"]

