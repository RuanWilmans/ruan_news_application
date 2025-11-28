"""
Sphinx configuration for the Sports News Application documentation.

This file configures Sphinx so that it can:

- Import the Django project (core, news, users apps).
- Automatically generate API documentation from docstrings using autodoc.
- Support Google / NumPy style docstrings via napoleon.
- Show source code links in the HTML output.

The docs folder lives next to the Django project root, so we add the
parent directory to ``sys.path`` before calling ``django.setup()``.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import django

# ---------------------------------------------------------------------------
# Add the project root to sys.path and configure Django
# ---------------------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
django.setup()

# ---------------------------------------------------------------------------
# Project information
# ---------------------------------------------------------------------------

project = "Sports News Application"
author = "Ruan Wilmans"

# ---------------------------------------------------------------------------
# General configuration
# ---------------------------------------------------------------------------

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
]

templates_path = ["_templates"]
exclude_patterns: list[str] = ["_build", "Thumbs.db", ".DS_Store"]

# Make sure members are documented in a sensible default order
autodoc_default_options = {
    "members": True,
    "undoc-members": False,
    "show-inheritance": True,
}
autodoc_member_order = "bysource"

# ---------------------------------------------------------------------------
# Options for HTML output
# ---------------------------------------------------------------------------

html_theme = "alabaster"
html_static_path = ["_static"]
