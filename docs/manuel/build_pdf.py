"""Génère le PDF du manuel StreamlitTurbo (lead magnet) depuis manuel-streamlitturbo.md.

Prérequis : pandoc et une distribution LaTeX avec xelatex (MiKTeX, TeX Live).
Usage : python docs/manuel/build_pdf.py

Les titres du Markdown sont numérotés à la main (« ## 1. Introduction ») :
ne jamais ajouter -N / --number-sections, sinon LaTeX ajoute ses propres
numéros devant (« 1.2 1. Introduction »).
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent

HEADER = (
    # lignes de code trop longues : retour à la ligne au lieu d'être coupées au bord de la page
    r"\usepackage{fvextra}"
    r"\DefineVerbatimEnvironment{Highlighting}{Verbatim}{breaklines,commandchars=\\\{\}}"
    # puces rondes : babel-french met des tirets cadratins par défaut
    r"\frenchsetup{StandardItemLabels=true}"
)

cmd = [
    "pandoc",
    str(HERE / "manuel-streamlitturbo.md"),
    "-o", str(HERE / "streamlitturbo-manuel.pdf"),
    # lualatex et pas xelatex : avec xelatex, le « - » des blocs de code en Consolas
    # se copie en U+2010, et une commande copiée depuis le PDF (‐‐version) ne marche plus
    "--pdf-engine=lualatex",
    "--toc",
    "--toc-depth=3",
    "-V", "documentclass=report",
    "-V", "lang=fr",
    "-V", "geometry:margin=2.5cm",
    "-V", "fontsize=11pt",
    # Latin Modern Mono n'a pas les caractères d'arborescence (│ ├ └ ─) : police système qui les a
    "-V", "monofont=" + ("Consolas" if sys.platform == "win32" else "DejaVu Sans Mono"),
    "-V", "monofontoptions=Scale=0.85",
    "-V", "header-includes=" + HEADER,
]
sys.exit(subprocess.run(cmd).returncode)
