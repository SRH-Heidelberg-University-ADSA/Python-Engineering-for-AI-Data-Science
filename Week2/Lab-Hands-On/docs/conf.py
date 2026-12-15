"""Sphinx settings."""

import os
import sys

sys.path.insert(0, os.path.abspath(".."))  # let Sphinx import our modules

project = "Week 2 Shop"
extensions = [
    "sphinx.ext.autodoc",   # read docstrings from the code
    "sphinx.ext.napoleon",  # understand "Args:" and "Returns:" sections
]
