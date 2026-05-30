"""Utilities for the PWFS artifact pipeline.

This module is intentionally compact in the anonymous artifact. The saved
outputs under artifacts/runs are the authoritative inputs for quick
reproduction; full reruns use the scripts in the scripts directory.
"""

from __future__ import annotations


def describe() -> str:
    return "candidate_language.py"
