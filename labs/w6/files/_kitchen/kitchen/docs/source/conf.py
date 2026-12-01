import os
import sys

sys.path.insert(0, os.path.abspath("../.."))

project = "Kitchen Management"
author = "Баг"
language = "mn"
extensions = ["sphinx.ext.autodoc", "sphinx.ext.viewcode", "sphinx.ext.napoleon"]
html_theme = "sphinx_rtd_theme"
autodoc_member_order = "bysource"
nitpicky = True
