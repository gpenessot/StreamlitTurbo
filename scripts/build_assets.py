#!/usr/bin/env python3
"""Génère les SVG du README (hero, pastilles, titres, offres, carte Hard Mode).

Même identité visuelle que le profil github.com/gpenessot (Geist + Instrument Serif
+ JetBrains Mono, cartes sombres). Polices embarquées en base64 : GitHub affiche
les SVG en <img>, sans accès aux polices externes.

Usage : uv run python scripts/build_assets.py
Le README n'est pas généré : seuls les fichiers assets/*.svg sont réécrits.
Les dossiers assets/ et scripts/ sont hors de template/, Copier ne les copie pas.
"""

from __future__ import annotations

import base64
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
FONTS = ASSETS / "fonts"

FONT_FILES = {
    "geist": FONTS / "geist-latin.woff2",
    "serif": FONTS / "instrument-serif-italic-latin.woff2",
    "mono": FONTS / "jetbrains-mono-latin.woff2",
}

FONT_BODY = "'Geist', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
FONT_SERIF = "'Instrument Serif', Georgia, 'Times New Roman', serif"
FONT_MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

ICON_LINKEDIN = (
    "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-"
    "1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046"
    "c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286z"
    "M5.337 7.433a2.062 2.062 0 0 1-2.063-2.065 2.064 2.064 0 1 1 2.063 2.065z"
    "m1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729"
    "v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729"
    "C24 .774 23.2 0 22.222 0h.003z"
)

ICON_SUBSTACK = (
    "M22.539 8.242H1.46V5.406h21.08v2.836z"
    "M1.46 10.812V24L12 18.11 22.54 24V10.812H1.46z"
    "M22.54 0H1.46v2.836h21.08V0z"
)

ARROW = (
    '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>'
)

# (fichier, partie serif, partie dégradé, libellé droite)
HEADINGS = [
    ("probleme", "Tu te", "reconnais ?", "le vrai coût : 4 h par projet"),
    ("contenu", "Ce que tu obtiens", "instantanément.", "6 choses déjà réglées"),
    ("apercu", "Un", "aperçu.", "sortie de génération, zéro CSS"),
    ("demarrage", "Démarrage en", "3 minutes.", "uv · Copier · just"),
    ("boite", "Dans la", "boîte.", "arborescence · commandes"),
    ("deploiement", "Déployer", "sans surprise.", "Streamlit Cloud · uv.lock"),
    ("plus-loin", "Et si tu veux aller", "plus loin ?", "Streamlit Unleashed · Pack Intégral"),
    ("faq", "Questions", "fréquentes.", "FAQ"),
]


def esc(text: str) -> str:
    return xml_escape(text, {"'": "&apos;", '"': "&quot;"})


def font_css(fonts: dict[str, str], *keys: str) -> str:
    faces = {
        "geist": ("Geist", "normal", "400 800"),
        "serif": ("Instrument Serif", "italic", "400"),
        "mono": ("JetBrains Mono", "normal", "400 700"),
    }
    rules = [
        f"@font-face{{font-family:'{faces[k][0]}';font-style:{faces[k][1]};"
        f"font-weight:{faces[k][2]};"
        f"src:url(data:font/woff2;base64,{fonts[k]}) format('woff2');}}"
        for k in keys
    ]
    return f"<style>{''.join(rules)}</style>"


def svg_hero(fonts: dict[str, str]) -> str:
    style = font_css(fonts, "geist", "serif", "mono")
    return f"""<svg viewBox="0 0 900 314" width="900" height="314" xmlns="http://www.w3.org/2000/svg">
  <defs>
    {style}
    <pattern id="tGrid" width="48" height="48" patternUnits="userSpaceOnUse">
      <path d="M 48 0 L 0 0 0 48" fill="none" stroke="rgba(139,92,246,0.12)" stroke-width="1"/>
    </pattern>
    <radialGradient id="tGlow" cx="50%" cy="10%" r="65%">
      <stop offset="0%" stop-color="#7c3aed" stop-opacity="0.30"/>
      <stop offset="100%" stop-color="#050508" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="tBrand" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#a78bfa"/>
      <stop offset="100%" stop-color="#d946ef"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="899" height="313" rx="16" fill="#050508" stroke="#27272a"/>
  <rect x="0.5" y="0.5" width="899" height="313" rx="16" fill="url(#tGrid)"/>
  <rect x="0.5" y="0.5" width="899" height="313" rx="16" fill="url(#tGlow)"/>

  <rect x="36" y="26" width="356" height="28" rx="14" fill="rgba(139,92,246,0.12)" stroke="rgba(139,92,246,0.34)"/>
  <circle cx="52" cy="40" r="3.5" fill="#ff4b4b"/>
  <text x="65" y="44" fill="#c4b5fd" font-family="{FONT_BODY}" font-size="12.5" font-weight="500">StreamlitTurbo · template Copier par @gpenessot</text>

  <text x="36" y="106" fill="#fafafa" font-family="{FONT_SERIF}" font-style="italic" font-size="45">Arrête de recommencer tes projets</text>
  <text x="36" y="150" fill="url(#tBrand)" font-family="{FONT_BODY}" font-weight="800" font-size="38" letter-spacing="-1">Streamlit de zéro.</text>

  <line x1="36" y1="176" x2="864" y2="176" stroke="#27272a" stroke-width="1"/>

  <text x="36" y="206" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="15">Un template professionnel, généré en 30 secondes : architecture src/, thème soigné, composants</text>
  <text x="36" y="229" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="15">graphiques réutilisables, outillage moderne. Tu démarres à l&apos;étape 12, pas à l&apos;étape 1.</text>

  <rect x="36" y="256" width="210" height="28" rx="8" fill="#0e0e11" stroke="#27272a"/>
  <text x="141" y="274" text-anchor="middle" fill="#fafafa" font-family="{FONT_MONO}" font-size="12" font-weight="600">1 commande · 30 secondes</text>
  <rect x="256" y="256" width="96" height="28" rx="8" fill="#0e0e11" stroke="#27272a"/>
  <text x="304" y="274" text-anchor="middle" fill="#a78bfa" font-family="{FONT_MONO}" font-size="12" font-weight="600">4 thèmes</text>
  <rect x="362" y="256" width="276" height="28" rx="8" fill="#0e0e11" stroke="#27272a"/>
  <text x="500" y="274" text-anchor="middle" fill="#d4d4d8" font-family="{FONT_MONO}" font-size="12">uv · just · ruff · pytest · Copier</text>
</svg>
"""


def svg_pill(
    fonts: dict[str, str],
    label: str,
    width: int,
    *,
    primary: bool = False,
    icon: str | None = None,
) -> str:
    style = font_css(fonts, "geist")
    if primary:
        return f"""<svg viewBox="0 0 {width} 30" width="{width}" height="30" xmlns="http://www.w3.org/2000/svg">
  <defs>
    {style}
    <linearGradient id="ctaGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#8b5cf6"/>
      <stop offset="100%" stop-color="#7c3aed"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="{width - 1}" height="29" rx="14.5" fill="url(#ctaGrad)" stroke="rgba(196,181,253,0.4)"/>
  <text x="{width / 2:g}" y="19" text-anchor="middle" fill="#ffffff" font-family="{FONT_BODY}" font-size="12" font-weight="600">{esc(label)}</text>
</svg>
"""
    icon_markup = ""
    text_x = width / 2
    if icon:
        icon_markup = (
            f'  <svg x="13" y="8.5" width="13" height="13" viewBox="0 0 24 24">'
            f'<path fill="#a78bfa" d="{icon}"/></svg>\n'
        )
        text_x = width / 2 + 8
    return f"""<svg viewBox="0 0 {width} 30" width="{width}" height="30" xmlns="http://www.w3.org/2000/svg">
  <defs>{style}</defs>
  <rect x="0.5" y="0.5" width="{width - 1}" height="29" rx="14.5" fill="#0e0e11" stroke="#27272a"/>
{icon_markup}  <text x="{text_x:g}" y="19" text-anchor="middle" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12" font-weight="500">{esc(label)}</text>
</svg>
"""


def svg_heading(fonts: dict[str, str], serif: str, grad: str, right: str, gid: str) -> str:
    style = font_css(fonts, "geist", "serif", "mono")
    return f"""<svg viewBox="0 0 900 44" width="900" height="44" xmlns="http://www.w3.org/2000/svg">
  <defs>
    {style}
    <linearGradient id="hg-{gid}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#a78bfa"/>
      <stop offset="100%" stop-color="#d946ef"/>
    </linearGradient>
  </defs>
  <text x="0" y="30" fill="#fafafa" font-family="{FONT_SERIF}" font-style="italic" font-size="30">{esc(serif)}<tspan fill="url(#hg-{gid})" font-family="{FONT_BODY}" font-style="normal" font-weight="700" font-size="24" dx="7">{esc(grad)}</tspan></text>
  <text x="900" y="28" text-anchor="end" fill="#71717a" font-family="{FONT_MONO}" font-size="12">{esc(right)}</text>
  <line x1="0" y1="42" x2="900" y2="42" stroke="#27272a" stroke-width="1"/>
</svg>
"""


def svg_callout_hard_mode(fonts: dict[str, str]) -> str:
    style = font_css(fonts, "geist", "mono")
    return f"""<svg viewBox="0 0 900 112" width="900" height="112" xmlns="http://www.w3.org/2000/svg">
  <defs>
    {style}
    <linearGradient id="midForge" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1b130e"/>
      <stop offset="100%" stop-color="#0e0e11"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="899" height="111" rx="16" fill="url(#midForge)" stroke="#ea782b" stroke-opacity="0.55"/>
  <text x="26" y="33" fill="#fafafa" font-family="{FONT_BODY}" font-size="16" font-weight="700">Le template est propre. Ton code tiendra-t-il une revue d&apos;équipe ?</text>
  <text x="26" y="55" fill="#d4d4d8" font-family="{FONT_BODY}" font-size="13">Hard Mode est un anti-bootcamp : Git en équipe, bonnes pratiques de software engineering</text>
  <text x="26" y="73" fill="#d4d4d8" font-family="{FONT_BODY}" font-size="13">et dev agentique appliqué à la data, sous revue de code exigeante.</text>
  <text x="26" y="95" fill="#fb923c" font-family="{FONT_MONO}" font-size="12">Hard Mode 1:1 · 10 semaines · 1 PR par semaine relue par écrit</text>
  <rect x="704" y="37" width="170" height="38" rx="10" fill="#ea782b"/>
  <text x="777" y="60.5" text-anchor="middle" fill="#120f0d" font-family="{FONT_BODY}" font-size="13" font-weight="700">Voir Hard Mode</text>
  <svg x="844" y="49" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#120f0d" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
    {ARROW}
  </svg>
</svg>
"""


def svg_offer_unleashed(fonts: dict[str, str]) -> str:
    style = font_css(fonts, "geist", "mono")
    return f"""<svg viewBox="0 0 440 232" width="440" height="232" xmlns="http://www.w3.org/2000/svg">
  <defs>{style}</defs>
  <rect x="0.5" y="0.5" width="439" height="231" rx="16" fill="#0e0e11" stroke="#27272a"/>
  <text x="24" y="34" fill="#ff4b4b" font-family="{FONT_MONO}" font-size="11.5">LA FORMATION STREAMLIT</text>
  <text x="24" y="66" fill="#fafafa" font-family="{FONT_BODY}" font-size="22" font-weight="800">Streamlit Unleashed</text>
  <text x="24" y="90" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="13">De l&apos;app qui marche à l&apos;app qui tient en prod.</text>

  <text x="24" y="120" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5">· 7 modules · 44 leçons · 3 h+ de vidéo</text>
  <text x="24" y="140" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5">· Cache, auth OIDC / RBAC, Docker, CI/CD</text>
  <text x="24" y="160" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5">· 5 projets complets avec code source</text>

  <text x="24" y="206" fill="#fafafa" font-family="{FONT_BODY}" font-size="22" font-weight="700">297 €</text>
  <rect x="270" y="184" width="146" height="32" rx="10" fill="#141417" stroke="#3f3f46"/>
  <text x="333" y="204.5" text-anchor="middle" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5" font-weight="600">Voir le programme</text>
  <svg x="396" y="193" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#e4e4e7" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
    {ARROW}
  </svg>
</svg>
"""


def svg_offer_pack(fonts: dict[str, str]) -> str:
    style = font_css(fonts, "geist", "mono")
    return f"""<svg viewBox="0 0 440 232" width="440" height="232" xmlns="http://www.w3.org/2000/svg">
  <defs>
    {style}
    <linearGradient id="packBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1a1428"/>
      <stop offset="100%" stop-color="#0e0e11"/>
    </linearGradient>
    <linearGradient id="packBtn" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#8b5cf6"/>
      <stop offset="100%" stop-color="#7c3aed"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="439" height="231" rx="16" fill="url(#packBg)" stroke="rgba(139,92,246,0.55)"/>
  <text x="24" y="34" fill="#c4b5fd" font-family="{FONT_MONO}" font-size="11.5">LE MEILLEUR CHOIX · 4 FORMATIONS</text>
  <rect x="330" y="18" width="86" height="24" rx="12" fill="rgba(52,211,153,0.12)" stroke="rgba(52,211,153,0.4)"/>
  <text x="373" y="34" text-anchor="middle" fill="#34d399" font-family="{FONT_BODY}" font-size="11.5" font-weight="700">-345 €</text>
  <text x="24" y="66" fill="#fafafa" font-family="{FONT_BODY}" font-size="22" font-weight="800">Pack Intégral</text>
  <text x="24" y="90" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="13">Streamlit Unleashed inclus, plus trois autres formations.</text>

  <text x="24" y="120" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5">· Streamlit Unleashed · Portfolio Impactant</text>
  <text x="24" y="140" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5">· SQL Mastery · ShipData Starter Kit</text>
  <text x="24" y="160" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5">· Un paiement, accès à vie, mises à jour incluses</text>

  <text x="24" y="206" fill="#fafafa" font-family="{FONT_BODY}" font-size="22" font-weight="700">347 €<tspan dx="10" fill="#71717a" font-size="14" font-weight="500" text-decoration="line-through">692 €</tspan></text>
  <rect x="270" y="184" width="146" height="32" rx="10" fill="url(#packBtn)"/>
  <text x="333" y="204.5" text-anchor="middle" fill="#ffffff" font-family="{FONT_BODY}" font-size="12.5" font-weight="700">Voir le pack</text>
  <svg x="378" y="193" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
    {ARROW}
  </svg>
</svg>
"""


def svg_hard_mode(fonts: dict[str, str]) -> str:
    style = font_css(fonts, "geist", "serif", "mono")
    return f"""<svg viewBox="0 0 900 268" width="900" height="268" xmlns="http://www.w3.org/2000/svg">
  <defs>
    {style}
    <linearGradient id="hmFull" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#19120d"/>
      <stop offset="100%" stop-color="#0e0e11"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="899" height="267" rx="16" fill="url(#hmFull)" stroke="#352922"/>

  <rect x="32" y="24" width="214" height="25" rx="12.5" fill="rgba(234,120,43,0.16)" stroke="rgba(234,120,43,0.42)"/>
  <text x="48" y="40.5" fill="#fdba74" font-family="{FONT_BODY}" font-size="11.5" font-weight="700">ANTI-BOOTCAMP · 10 SEMAINES</text>
  <rect x="256" y="24" width="154" height="25" rx="12.5" fill="rgba(255,255,255,0.05)" stroke="#352922"/>
  <text x="272" y="40.5" fill="#d4d4d8" font-family="{FONT_BODY}" font-size="12" font-weight="500">Accompagnement 1:1</text>
  <rect x="420" y="24" width="144" height="25" rx="12.5" fill="rgba(251,191,36,0.10)" stroke="rgba(251,191,36,0.28)"/>
  <text x="436" y="40.5" fill="#fcd34d" font-family="{FONT_BODY}" font-size="12" font-weight="500">2 entrées par mois</text>

  <text x="32" y="86" fill="#fafafa" font-family="{FONT_BODY}" font-size="28" font-weight="800">Hard<tspan fill="#ea782b">·</tspan>Mode</text>
  <text x="194" y="85" fill="#d4d4d8" font-family="{FONT_SERIF}" font-style="italic" font-size="25">: l&apos;anti-bootcamp data, les mains dans le cambouis</text>

  <text x="32" y="114" fill="#d4d4d8" font-family="{FONT_BODY}" font-size="13.5">Un template te fait gagner 4 heures. Hard Mode t&apos;apprend à livrer du code qu&apos;une équipe accepte de relire.</text>

  <rect x="32" y="132" width="268" height="70" rx="12" fill="#191411" stroke="#352922"/>
  <text x="46" y="154" fill="#fb923c" font-family="{FONT_MONO}" font-size="11.5">01 · GIT EN ÉQUIPE</text>
  <text x="46" y="174" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5">Branches, pull requests, revues</text>
  <text x="46" y="191" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="12">de code et historique propre.</text>

  <rect x="316" y="132" width="268" height="70" rx="12" fill="#191411" stroke="#352922"/>
  <text x="330" y="154" fill="#fbbf24" font-family="{FONT_MONO}" font-size="11.5">02 · SOFTWARE ENGINEERING</text>
  <text x="330" y="174" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5">Tests, CI, architecture modulaire,</text>
  <text x="330" y="191" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="12">qualité et mise en production.</text>

  <rect x="600" y="132" width="268" height="70" rx="12" fill="#191411" stroke="#352922"/>
  <text x="614" y="154" fill="#c4b5fd" font-family="{FONT_MONO}" font-size="11.5">03 · DEV AGENTIQUE DATA</text>
  <text x="614" y="174" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5">Piloter des agents IA avec méthode,</text>
  <text x="614" y="191" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="12">vérifier et défendre chaque ligne.</text>

  <rect x="32" y="218" width="256" height="32" rx="10" fill="#ea782b"/>
  <text x="50" y="238.5" fill="#120f0d" font-family="{FONT_BODY}" font-size="13" font-weight="700">Voir le programme et candidater</text>
  <svg x="260" y="227" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#120f0d" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
    {ARROW}
  </svg>
  <text x="308" y="238.5" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="12.5">1 PR/semaine · revue écrite sous 48h · 2 dépôts publics · URL en prod</text>
</svg>
"""


def svg_footer_card(
    fonts: dict[str, str],
    kicker: str,
    title: str,
    subtitle: str,
    accent: str,
    fill: str,
    stroke: str,
) -> str:
    style = font_css(fonts, "geist")
    return f"""<svg viewBox="0 0 292 94" width="292" height="94" xmlns="http://www.w3.org/2000/svg">
  <defs>{style}</defs>
  <rect x="0.5" y="0.5" width="291" height="93" rx="14" fill="{fill}" stroke="{stroke}"/>
  <text x="20" y="27" fill="#71717a" font-family="{FONT_BODY}" font-size="12" font-weight="500">{esc(kicker)}</text>
  <text x="20" y="54" fill="#fafafa" font-family="{FONT_BODY}" font-size="16.5" font-weight="700">{esc(title)}</text>
  <text x="20" y="77" fill="{accent}" font-family="{FONT_BODY}" font-size="12.5" font-weight="500">{esc(subtitle)}</text>
</svg>
"""


def main() -> None:
    fonts = {k: base64.b64encode(p.read_bytes()).decode("ascii") for k, p in FONT_FILES.items()}

    svgs = {
        "hero.svg": svg_hero(fonts),
        "cta-demarrer.svg": svg_pill(fonts, "Générer mon projet", 146, primary=True),
        "cta-hard-mode.svg": svg_pill(fonts, "Hard Mode 1:1", 118),
        "cta-pack-integral.svg": svg_pill(fonts, "Pack Intégral · 347 €", 158),
        "cta-datagyver.svg": svg_pill(fonts, "DataGyver · 1 500+", 162, icon=ICON_SUBSTACK),
        "cta-linkedin.svg": svg_pill(fonts, "LinkedIn · 30k+", 146, icon=ICON_LINKEDIN),
        "callout-hard-mode.svg": svg_callout_hard_mode(fonts),
        "offer-unleashed.svg": svg_offer_unleashed(fonts),
        "offer-pack-integral.svg": svg_offer_pack(fonts),
        "hard-mode.svg": svg_hard_mode(fonts),
        "footer-hard-mode.svg": svg_footer_card(
            fonts, "Anti-bootcamp · 1:1", "Hard Mode",
            "Git · software eng. · dev agentique", "#fb923c", "#17110d", "#ea782b",
        ),
        "footer-datagyver.svg": svg_footer_card(
            fonts, "Newsletter gratuite", "DataGyver",
            "1 500+ abonnés · chaque semaine", "#e879f9", "#0e0e11", "#27272a",
        ),
        "footer-pack-integral.svg": svg_footer_card(
            fonts, "Les 4 formations · 347 €", "Pack Intégral",
            "Au lieu de 692 € · accès à vie", "#a78bfa", "#12101a", "rgba(139,92,246,0.42)",
        ),
    }
    for name, serif, grad, right in HEADINGS:
        svgs[f"heading-{name}.svg"] = svg_heading(fonts, serif, grad, right, name)

    for name, content in svgs.items():
        (ASSETS / name).write_text(content, encoding="utf-8", newline="\n")
    print(f"{len(svgs)} SVG écrits dans {ASSETS}")


if __name__ == "__main__":
    main()
