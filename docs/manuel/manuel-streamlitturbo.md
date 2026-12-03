# Manuel StreamlitTurbo

**Version 1.0 - Template Professionnel pour Applications Streamlit**

## Table des matières

1. [Introduction](#introduction)
2. [Prérequis et Installation](#prérequis-et-installation)
3. [Architecture du Template](#architecture-du-template)
4. [Génération d’un Projet](#génération-dun-projet)
5. [Structure du Projet Généré](#structure-du-projet-généré)
6. [Gestion des Dépendances avec uv](#gestion-des-dépendances-avec-uv)
7. [Automatisation avec Just](#automatisation-avec-just)
8. [Système de Thèmes](#système-de-thèmes)
9. [Composants Réutilisables](#composants-réutilisables)
10. [Créer un Composant Custom](#créer-un-composant-custom)
11. [Déploiement avec Docker Compose](#déploiement-avec-docker-compose)
12. [Bonnes Pratiques](#bonnes-pratiques)

## 1. Introduction

### 1.1 Qu’est-ce que StreamlitTurbo ?

StreamlitTurbo est un template professionnel pour créer des applications Streamlit. Il ne s’agit pas d’une application Streamlit en elle-même, mais d’un générateur de projets basé sur Copier qui vous permet de démarrer avec une architecture complète et des composants prêts à l’emploi.

Le template résout les problèmes courants rencontrés lors du démarrage d’un projet Streamlit :

- Configuration initiale chronophage

- Absence de structure modulaire claire

- Gestion manuelle des dépendances

- Répétition du code pour les composants visuels

- Configuration des thèmes complexe

- Absence d’automatisation des tâches courantes

### 1.2 Philosophie du template

StreamlitTurbo repose sur trois principes fondamentaux :

**Modularité** : Chaque composant visuel, chaque fonction utilitaire, chaque page est isolée dans son propre fichier. Cette séparation permet une maintenance aisée et favorise la réutilisation du code.

**Modernité** : Le template utilise les outils les plus récents de l’écosystème Python. Au lieu de pip et requirements.txt, nous utilisons uv et pyproject.toml. Au lieu de makefiles ou de scripts bash, nous utilisons just pour l’automatisation.

**Professionnalisme** : Le code généré respecte les conventions de nommage Python (PEP 8), inclut des docstrings, utilise le typage (type hints), et organise le code selon les standards de l’industrie.

### 1.3 Public visé

Ce manuel s’adresse aux développeurs Python qui souhaitent créer des applications Streamlit de qualité professionnelle. Que vous soyez data scientist, data analyst, data engineer ou développeur full-stack, ce template vous fera gagner plusieurs heures sur chaque nouveau projet.

Le niveau requis : vous devez maîtriser les bases de Python (fonctions, classes, imports) et avoir déjà utilisé Streamlit au moins une fois. Les concepts avancés comme la gestion de l’état avec session_state ou le cache seront expliqués dans le contexte du template.

## 2. Prérequis et Installation

### 2.1 Prérequis système

Avant de commencer, assurez-vous que votre environnement de développement dispose des éléments suivants :

**Python 3.9 ou supérieur** : Le template est compatible avec Python 3.9, 3.10, 3.11 et 3.12. Vérifiez votre version :

```bash
python --version
```

Si Python n’est pas installé ou si la version est inférieure à 3.9, téléchargez la dernière version depuis python.org.

**Git** : Nécessaire pour cloner le dépôt et gérer les versions de vos projets générés. Vérifiez l’installation :

```bash
git --version
```

**Un éditeur de code** : Visual Studio Code, PyCharm, ou tout autre IDE supportant Python. VS Code est recommandé car il offre un excellent support pour Python et Streamlit.

### 2.2 Installation de uv

uv est le gestionnaire de paquets moderne que nous utilisons pour remplacer pip. Il est beaucoup plus rapide et gère nativement les fichiers pyproject.toml.

Installation sur Linux/macOS :

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Installation sur Windows (PowerShell) :

```bash
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Alternative sur tous les systèmes (via pip) :

```bash
pip install uv
```

Vérifiez l’installation :

```bash
uv --version
```

### 2.3 Installation de just

just est un command runner qui permet d’automatiser les tâches de développement. C’est une alternative moderne à make, écrite en Rust, qui fonctionne de manière identique sur Windows, Linux et macOS.

Installation sur Linux/macOS :

```bash
curl --proto '=https' --tlsv1.2 -sSf https://just.systems/install.sh | bash -s -- --to ~/.local/bin
```

Installation sur macOS (via Homebrew) :

```bash
brew install just
```

Installation sur Windows (via Scoop) :

```bash
scoop install just
```

Installation sur Windows (via Chocolatey) :

```bash
choco install just
```

Alternative sur tous les systèmes (via cargo, le gestionnaire de paquets Rust) :

```bash
cargo install just
```

Vérifiez l’installation :

```bash
just --version
```

### 2.4 Installation de Copier

Copier est l’outil qui permet de générer des projets à partir du template. Il pose des questions interactives et génère les fichiers en fonction de vos réponses.

Installation via uv (recommandé) :

```bash
uv tool install copier
```

Installation via pip :

```bash
pip install copier
```

Vérifiez l’installation :

```bash
copier --version
```

### 2.5 Vérification complète de l’environnement

Pour vous assurer que tout est correctement installé, exécutez ces commandes :

```bash
python --version    # Doit afficher 3.9 ou supérieur
git --version       # Doit afficher la version de git
uv --version        # Doit afficher la version de uv
just --version      # Doit afficher la version de just
copier --version    # Doit afficher la version de copier
```

Si toutes ces commandes retournent une version sans erreur, votre environnement est prêt.

## 3. Architecture du Template

### 3.1 Comprendre la différence : Template vs Application

Il est crucial de comprendre que StreamlitTurbo n’est pas une application Streamlit que vous clonez et modifiez. C’est un template qui génère des applications Streamlit.

Voici la différence concrète :

**Template (ce que vous téléchargez)** :

- Contient des fichiers `.jinja` avec des variables à substituer
- Structure dans le dossier `template/`
- Fichier `copier.yml` qui définit les questions à poser
- Utilisé pour générer des projets, pas pour être exécuté directement

**Application générée (ce que vous utilisez)** :

- Fichiers Python normaux (`.py`)
- Structure personnalisée selon vos réponses
- Nom de projet, auteur, dépendances adaptés
- Prête à être exécutée avec `streamlit run main.py`

### 3.2 Structure du repository template

Quand vous clonez ou téléchargez StreamlitTurbo, voici l’organisation des fichiers :

```
StreamlitTurbo/
├── copier.yml                    # Configuration du template
├── pyproject.toml                # Dépendances du template lui-même
├── uv.lock                       # Fichier de verrouillage uv
├── README.md                     # Documentation du template
├── CLAUDE.md                     # Guide pour l'IA Claude
└── template/                     # Dossier contenant les fichiers template
    ├── main.py.jinja
    ├── pyproject.toml.jinja
    ├── justfile.jinja
    ├── .gitignore.jinja
    ├── README.md.jinja
    ├── .streamlit/
    │   └── config.toml.jinja
    ├── src/
    │   └── {{project_slug}}/
    │       ├── __init__.py.jinja
    │       ├── __main__.py.jinja
    │       ├── pages/
    │       │   ├── __init__.py
    │       │   ├── 1_home.py.jinja
    │       │   ├── 2_dashboard.py.jinja
    │       │   └── 3_settings.py.jinja
    │       ├── components/
    │       │   ├── __init__.py
    │       │   ├── charts.py.jinja
    │       │   ├── footer.py.jinja
    │       │   └── sidebar.py.jinja
    │       └── utils/
    │           ├── __init__.py
    │           └── helpers.py.jinja
    ├── static/
    │   └── fonts/
    │       ├── Poppins-*.ttf
    │       └── Lato-*.ttf
    └── data/
        └── (fichiers de données exemple)
```

### 3.3 Le fichier copier.yml

Le fichier `copier.yml` est le cerveau du template. Il définit les variables qui seront utilisées pour personnaliser les fichiers générés.

Chaque variable possède :

**type** : Le type de données (str pour texte, bool pour booléen, choix multiples via choices)

**help** : Le texte d’aide affiché à l’utilisateur lors de la génération

**placeholder** : Un exemple de valeur pour guider l’utilisateur

**default** : La valeur par défaut si l’utilisateur ne répond pas

**validator** : Une validation optionnelle pour s’assurer que la réponse est correcte

**choices** : Pour les questions à choix multiples, la liste des options

Exemple d’une variable dans copier.yml :

```yaml
project_name:
  type: str
  help: "Nom de votre projet Streamlit"
  placeholder: "Mon Super Dashboard"
```

Quand Copier génère le projet, si l’utilisateur répond “Analytics Pro”, alors partout où il y a `{{ project_name }}` dans les fichiers template, cela sera remplacé par “Analytics Pro”.

### 3.4 La syntaxe Jinja2

Les fichiers template utilisent la syntaxe Jinja2 pour la substitution de variables et la logique conditionnelle.

**Substitution simple** :

```toml
# Dans le template
name = "{{ project_slug }}"

# Devient après génération (si project_slug = "mon_dashboard")
name = "mon_dashboard"
```

**Transformation de variable** :

```python
# Dans le template
from {{ project_slug | replace('-', '_') }}.components import charts

# Devient après génération (si project_slug = "mon-dashboard")
from mon_dashboard.components import charts
```

Le filtre `replace('-', '_')` remplace les tirets par des underscores, car les noms de modules Python ne peuvent pas contenir de tirets.

**Conditions** :

```toml
# Dans le template
dependencies = [
    "streamlit>=1.28.0",
{% if use_sample_data %}    "faker>=19.0.0",{% endif %}
]

# Si use_sample_data = true, devient :
dependencies = [
    "streamlit>=1.28.0",
    "faker>=19.0.0",
]

# Si use_sample_data = false, devient :
dependencies = [
    "streamlit>=1.28.0",
]
```

**Échapper les accolades** : Parfois, vous avez besoin d’accolades dans le code généré (pour les f-strings Python, par exemple). Pour éviter que Jinja2 ne les interprète comme des variables, utilisez `{{ "{{" }}` et `{{ "}}" }}` :

```toml
# Dans le template
message = "Bonjour {{ "{{" }} name {{ "}}" }}"

# Devient après génération
message = "Bonjour {{ name }}"
```

### 3.5 Les fichiers .jinja

Tous les fichiers qui contiennent des variables ou de la logique Jinja2 portent l’extension `.jinja`. Lors de la génération, Copier :

1. Lit le fichier template
2. Remplace toutes les variables et évalue la logique
3. Supprime l’extension `.jinja`
4. Écrit le fichier résultant dans le projet généré

Exemple : `main.py.jinja` → `main.py`

### 3.6 Les placeholders dans les chemins

Certains dossiers ont des noms dynamiques. Par exemple :

```
src/{{project_slug}}/pages/
```

Quand l’utilisateur spécifie `project_slug = "analytics_app"`, le dossier généré sera :

```
src/analytics_app/pages/
```

Cela permet d’avoir une structure de module Python correcte où le nom du package correspond au nom technique du projet.

## 4. Génération d’un Projet

### 4.1 Cloner ou télécharger le template

Avant de générer votre premier projet, vous devez obtenir le template. Deux options :

**Option 1 : Cloner depuis GitHub**

```bash
git clone https://github.com/gpenessot/StreamlitTurbo.git
cd StreamlitTurbo
```

**Option 2 : Générer directement depuis GitHub**

Vous pouvez aussi utiliser Copier directement avec l’URL GitHub, sans cloner d’abord :

```bash
copier copy https://github.com/gpenessot/StreamlitTurbo.git mon-nouveau-projet
```

Cette méthode est plus rapide car elle génère directement votre projet sans conserver le template localement.

### 4.2 Lancer la génération

Pour générer un nouveau projet à partir du template local :

```bash
copier copy StreamlitTurbo mon-nouveau-projet
```

Ou depuis GitHub directement :

```bash
copier copy gh:gpenessot/StreamlitTurbo mon-nouveau-projet
```

Copier va vous poser une série de questions. Voici ce que signifie chaque question et comment y répondre.

### 4.3 Questions posées par Copier

**Nom de votre projet Streamlit**

```
project_name (Mon Super Dashboard):
```

C’est le nom d’affichage de votre application. Il apparaîtra dans l’interface, dans le README, dans le footer. Utilisez des majuscules, des espaces, des accents si nécessaire.

Exemples : “Tableau de Bord Marketing”, “Analytics Ventes 2024”, “Dashboard RH”

**Nom technique du projet**

```
project_slug (mon_super_dashboard):
```

C’est le nom technique utilisé pour le dossier, le module Python, les imports. Il doit contenir uniquement des lettres minuscules, des chiffres et des underscores. Pas de tirets, pas d’espaces, pas de caractères spéciaux. Le validator vérifie automatiquement que votre réponse est valide. Si vous entrez “mon-projet” (avec un tiret), Copier affichera une erreur.

Exemples : “dashboard_marketing”, “analytics_ventes”, “app_rh”

**Description courte de votre projet**

```
project_description (Une application Streamlit moderne et intuitive):
```

Une phrase courte qui décrit ce que fait votre application. Cette description apparaîtra dans le README et dans la page d’accueil.

Exemples : “Analyse en temps réel des ventes e-commerce”, “Suivi des KPIs de l’équipe marketing”, “Visualisation des données RH”

**Votre nom complet**

```
author_name (Jean Dupont):
```

Votre nom tel qu’il apparaîtra dans les métadonnées du projet, le README, le footer.

**Votre email**

```
author_email (jean.dupont@example.com):
```

Votre adresse email professionnelle. Le validator vérifie qu’elle contient un @.

**Version Python minimale**

```
python_version
  1 - 3.9
  2 - 3.10
  3 - 3.11
  4 - 3.12
Choose from 1, 2, 3, 4 (3.9):
```

Choisissez la version minimale de Python requise pour votre projet. Par défaut, 3.9 assure une large compatibilité. Choisissez 3.11 ou 3.12 si vous voulez utiliser les fonctionnalités les plus récentes.

**Inclure des données d’exemple**

```
use_sample_data (true):
```

Si vous choisissez `true`, le projet inclura la bibliothèque Faker pour générer des données d’exemple. Utile pour tester l’application immédiatement. Répondez `false` si vous avez déjà vos propres données.

**Thème par défaut de l’interface**

```
streamlit_theme
  1 - Dark (Spotify style)
  2 - Light (Éclair style)
  3 - Blue (Corporate)
  4 - Green (Nature)
Choose from 1, 2, 3, 4 (dark):
```

Sélectionnez le thème visuel de votre application. Chaque thème définit les couleurs, les polices, l’apparence générale. Nous détaillerons les thèmes dans la section 8.

**Inclure une page d’analytics de démonstration**

```
include_analytics_page (true):
```

Si vous choisissez `true`, le projet incluera une page dashboard complète avec des graphiques interactifs pour vous servir d’exemple.

### 4.4 Exemple de session complète

Voici un exemple complet de génération :

```
$ copier copy StreamlitTurbo analytics-ventes

Nom de votre projet Streamlit
   Mon Super Dashboard
   Analytics Ventes Pro

Nom technique du projet (sans espaces ni caractères spéciaux)
   mon_super_dashboard
   analytics_ventes_pro

Description courte de votre projet
   Une application Streamlit moderne et intuitive
   Tableau de bord des ventes en temps réel

Votre nom complet
   Jean Dupont
   Marie Martin

Votre email
   jean.dupont@example.com
   marie.martin@entreprise.fr

Version Python minimale
   (1) 3.9
   (2) 3.10
   (3) 3.11
   (4) 3.12
   Choose from 1, 2, 3, 4
   3.11

Inclure des données d'exemple pour tester l'app ?
   (1) true
   (2) false
   Choose from 1, 2
   true

Thème par défaut de l'interface
   (1) Dark (Spotify style)
   (2) Light (Éclair style)
   (3) Blue (Corporate)
   (4) Green (Nature)
   Choose from 1, 2, 3, 4
   1
Inclure une page d'analytics de démonstration ?
   (1) true
   (2) false
   Choose from 1, 2
   true
```

Après avoir répondu à toutes les questions, Copier affichera :

```
Votre template Streamlit démo a été créé avec succès !

Votre projet: Analytics Ventes Pro
Répertoire: analytics_ventes_pro

Prochaines étapes:
1. cd analytics_ventes_pro
2. pip install -r requirements.txt
3. streamlit run main.py

Ce template démo vous donne un aperçu des bonnes pratiques Streamlit.
   Pour une version complète avec tests, CI/CD, déploiement et bien plus,
   découvrez notre formation avancée !

Besoin d'aide ? Consultez le README.md généré
```

### 4.5 Première exécution

Entrez dans le dossier généré :

```bash
cd analytics_ventes_pro
```

Avec just (recommandé) :

```bash
just setup
just run
```

Sans just : `uv venv` `uv sync` `uv run streamlit run main.py`

Votre navigateur s’ouvrira automatiquement sur `http://localhost:8501` et vous verrez votre application Streamlit avec le thème choisi, votre nom, votre description.

## 5. Structure du Projet Généré

### 5.1 Vue d’ensemble

Après génération, votre projet a la structure suivante (exemple pour `analytics_ventes_pro`) :

```
analytics_ventes_pro/
├── main.py                              # Point d'entrée de l'application
├── pyproject.toml                       # Configuration et dépendances
├── uv.lock                              # Fichier de verrouillage des versions
├── requirements.txt                     # Généré pour Streamlit Cloud
├── justfile                             # Commandes d'automatisation
├── .gitignore                           # Fichiers à ignorer par git
├── README.md                            # Documentation du projet
├── .streamlit/
│   └── config.toml                      # Configuration Streamlit et thème
├── src/
│   └── analytics_ventes_pro/
│       ├── __init__.py
│       ├── __main__.py
│       ├── pages/
│       │   ├── __init__.py
│       │   ├── 1_home.py                # Page d'accueil
│       │   ├── 2_dashboard.py           # Dashboard analytics
│       │   └── 3_settings.py            # Page paramètres
│       ├── components/
│       │   ├── __init__.py
│       │   ├── charts.py                # Composants graphiques Plotly
│       │   ├── footer.py                # Composant footer
│       │   └── sidebar.py               # Composant sidebar
│       └── utils/
│           ├── __init__.py
│           └── helpers.py               # Fonctions utilitaires
├── static/
│   └── fonts/
│       ├── Poppins-Regular.ttf
│       ├── Poppins-Medium.ttf
│       ├── Poppins-SemiBold.ttf
│       ├── Poppins-Bold.ttf
│       ├── Lato-Regular.ttf
│       ├── Lato-Bold.ttf
│       └── Lato-Italic.ttf
└── data/
    └── (vos fichiers de données)
```

### 5.2 Le fichier main.py

Le fichier `main.py` est le point d’entrée de votre application. C’est lui que vous exécutez avec `streamlit run main.py`.

```python
#!/usr/bin/env python3
"""
Analytics Ventes Pro
Tableau de bord des ventes en temps réel

Auteur: Marie Martin <marie.martin@entreprise.fr>
"""

import sys
from pathlib import Path

# Ajouter le dossier src au PYTHONPATH
sys.path.insert(0, str(Path(__file__).parent / "src"))

import streamlit as st

# Configuration de la page
st.set_page_config(
    page_title="Analytics Ventes Pro",
    page_icon=":material/dashboard:",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Définition des pages avec navigation top
pages = [
    st.Page(
        "src/analytics_ventes_pro/pages/1_home.py",
        title="Accueil",
        icon=":material/home:",
        default=True
    ),
    st.Page(
        "src/analytics_ventes_pro/pages/2_dashboard.py",
        title="Dashboard",
        icon=":material/insert_chart:"
    ),
    st.Page(
        "src/analytics_ventes_pro/pages/3_settings.py",
        title="Paramètres",
        icon=":material/settings:"
    ),
]

# Navigation en position top
page = st.navigation(pages, position="top")

# Exécution de la page
page.run()
```

**Détail technique important : sys.path.insert()**

La ligne `sys.path.insert(0, str(Path(__file__).parent / "src"))` est cruciale. Elle ajoute le dossier `src/` au chemin de recherche des modules Python. Sans cette ligne, Python ne pourrait pas trouver le module `analytics_ventes_pro`.

Grâce à cette manipulation, vous pouvez importer vos modules de manière propre :

```python
from analytics_ventes_pro.components import charts
from analytics_ventes_pro.utils import helpers
```

Au lieu de navigations relatives complexes comme :

```python
from ..components import charts  # À éviter
```

**La navigation moderne avec st.navigation()** Streamlit introduit depuis la version 1.28 un système de navigation intégré qui remplace l’ancienne approche avec st.sidebar et multipage apps. Le template utilise ce système moderne avec `position="top"`, ce qui place la navigation en haut de la page au lieu de la sidebar.

Chaque page est définie avec :

- Le chemin vers le fichier Python
- Un titre affiché dans la navigation
- Une icône Material Design
- Un flag `default=True` pour la page d’accueil

### 5.3 Le fichier pyproject.toml

Le fichier `pyproject.toml` est le standard moderne pour déclarer les métadonnées et dépendances d’un projet Python. Il remplace l’ancien `setup.py` et fonctionne avec uv, pip, poetry et d’autres gestionnaires.

```toml
[project]
name = "analytics_ventes_pro"
version = "1.0.0"
description = "Tableau de bord des ventes en temps réel"
readme = "README.md"
requires-python = ">=3.11"
authors = [
    { name = "Marie Martin", email = "marie.martin@entreprise.fr" }
]

dependencies = [
    "streamlit>=1.28.0",
    "pandas>=2.0.0",
    "numpy>=1.24.0",
    "plotly>=5.15.0",
    "altair>=5.0.0",
    "python-dotenv>=1.0.0",
    "faker>=19.0.0",  # Seulement si use_sample_data = true
]

[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "ruff>=0.1.0",
    "mypy>=1.7.0",
]

[tool.ruff]
line-length = 100
target-version = "py311"

[tool.ruff.lint]
select = ["E", "F", "I", "N", "W"]
ignore = []

[tool.mypy]
python_version = "3.11"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = false
[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
```

**Section [project]** : Métadonnées du projet (nom, version, description, auteurs)

**dependencies** : Les bibliothèques nécessaires pour exécuter l’application en production

**[project.optional-dependencies]** : Les dépendances optionnelles, ici regroupées sous `dev` pour le développement (tests, linting, type checking)

**[tool.ruff]** : Configuration de Ruff, l’outil de formatage et de linting ultra-rapide écrit en Rust

**[tool.mypy]** : Configuration de MyPy pour la vérification de types statique

**[tool.pytest.ini_options]** : Configuration de pytest pour les tests unitaires

### 5.4 Le dossier .streamlit/

Le dossier `.streamlit/` contient la configuration de Streamlit. Le fichier principal est `config.toml`.

Ce fichier contrôle :

- Le comportement du serveur (auto-reload, taille max des uploads)
- Les paramètres de sécurité (XSRF protection)
- Le thème visuel complet (couleurs, polices, rayons des boutons)
- Les polices customisées

La section `[server]` :

```toml
[server]
runOnSave = true                  # Rechargement auto quand vous sauvegardez
maxUploadSize = 200               # Taille max des fichiers uploadés (Mo)
enableXsrfProtection = true       # Protection CSRF
enableStaticServing = true        # Servir les fichiers statiques (fonts)
```

La section `[browser]` :

```toml
[browser]
gatherUsageStats = false          # Désactive la télémétrie Streamlit
```

Les sections de polices customisées :

```toml
[[theme.fontFaces]]
family = "Poppins"
url = "app/static/fonts/Poppins-Regular.ttf"
style = "normal"
weight = 400
```

Chaque `[[theme.fontFaces]]` définit une variante de police (regular, bold, italic). Le template charge 7 fichiers de polices pour avoir Poppins et Lato dans différents poids.

La section `[theme]` définit toutes les couleurs et styles (voir section 8 pour les détails).

### 5.5 Le dossier src/

Le dossier `src/` contient tout le code source de l’application, organisé en module Python. L’architecture suit le pattern “src layout” recommandé par la communauté Python. **src/analytics_ventes_pro/init.py** : Fichier initialisateur du module, généralement vide ou contenant les imports principaux

**src/analytics_ventes_pro/main.py** : Permet d’exécuter le module avec `python -m` `analytics_ventes_pro`

**src/analytics_ventes_pro/pages/** : Contient les pages de l’application

Chaque page est un fichier Python autonome avec une fonction `main()` qui est appelée quand l’utilisateur navigue vers cette page.

**src/analytics_ventes_pro/components/** : Contient les composants réutilisables

Les composants sont des fonctions qui génèrent des éléments d’interface (graphiques, footer, sidebar). Ils peuvent être importés et utilisés dans n’importe quelle page.

**src/analytics_ventes_pro/utils/** : Contient les fonctions utilitaires

Le fichier `helpers.py` contient plus de 50 fonctions pour formater des nombres, filtrer des DataFrames, gérer le cache, exporter des données, etc.

### 5.6 Le dossier static/

Le dossier `static/` contient les ressources statiques de l’application : polices, images, CSS personnalisés, fichiers JavaScript si nécessaire.

Les polices sont essentielles au thème visuel. Le template inclut :

**Poppins** : Police moderne sans-serif utilisée pour les titres - Regular (400), Medium (500), SemiBold (600), Bold (700)

**Lato** : Police sans-serif lisible utilisée pour le corps de texte - Regular (400), Bold (700), Italic (400)

Ces polices sont chargées dans `.streamlit/config.toml` et appliquées via la configuration du thème.

### 5.7 Le dossier data/

Le dossier `data/` est prévu pour stocker vos fichiers de données (CSV, JSON, Parquet, etc.). Il est vide par défaut, sauf si vous avez choisi d’inclure des données d’exemple.

Le `.gitignore` est configuré pour ne pas committer les gros fichiers de données par défaut. Si vous voulez versionner certains fichiers, décommentez les lignes dans `.gitignore`.

## 6. Gestion des Dépendances avec uv

### 6.1 Pourquoi uv au lieu de pip ?

uv est un gestionnaire de paquets Python nouvelle génération, écrit en Rust, qui remplace pip/virtualenv. Il résout plusieurs problèmes de l’écosystème Python traditionnel :

**Vitesse** : uv est 10 à 100 fois plus rapide que pip. L’installation de dépendances qui prenait 30 secondes avec pip prend 1 à 3 secondes avec uv.

**Résolution de dépendances** : uv utilise un resolver moderne qui gère mieux les conflits de versions et produit des installations plus cohérentes. **Support natif de pyproject.toml** : uv lit directement le fichier `pyproject.toml` sans conversion nécessaire. Pas besoin de générer un requirements.txt pour installer.

**Environnements virtuels intégrés** : uv crée et gère les venv automatiquement.

**Lock file** : uv génère un fichier `uv.lock` qui verrouille les versions exactes de toutes les dépendances (directes et transitives), garantissant des installations identiques sur toutes les machines.

### 6.2 Le workflow uv

Le template StreamlitTurbo suit ce workflow :

1. Déclarer les dépendances dans `pyproject.toml`
2. Synchroniser avec `uv sync` (crée le venv et installe)
3. uv génère ou met à jour `uv.lock`
4. Committer `pyproject.toml` ET `uv.lock` dans git
5. Sur une autre machine : `uv sync` lit le lock file et installe exactement les mêmes versions

### 6.3 Commandes essentielles

**Créer un environnement virtuel** `uv venv`

Crée un dossier `.venv/` avec un environnement virtuel Python. Par défaut, uv utilise la version de Python détectée sur le système. Vous pouvez spécifier une version :

```bash
uv venv --python 3.11
```

**Synchroniser les dépendances** `uv sync`

Cette commande : 1. Lit `pyproject.toml` 2. Crée le venv s’il n’existe pas 3. Résout toutes les dépendances (directes et transitives) 4. Installe les versions résolues 5. Met à jour `uv.lock`

C’est la commande que vous utilisez après avoir cloné un projet ou après avoir modifié `pyproject.toml`.

**Ajouter une dépendance**

```bash
uv add pandas
```

Cette commande : 1. Ajoute `pandas` à la section `dependencies` de `pyproject.toml` 2. Résout la meilleure version compatible 3. Met à jour `pyproject.toml` avec `pandas>=X.Y.Z` 4. Installe pandas et ses dépendances 5. Met à jour `uv.lock`

Vous pouvez spécifier une version :

```bash
uv add "pandas>=2.0.0"
uv add "pandas==2.1.0"
uv add "pandas~=2.1"  # 2.1.x uniquement
```

**Ajouter une dépendance de développement**

```bash
uv add --dev pytest
```

Ajoute pytest dans la section `[project.optional-dependencies]` sous `dev`. Ces dépendances ne sont pas installées en production.

**Supprimer une dépendance**

```bash
uv remove pandas
```

Supprime pandas de `pyproject.toml` et désinstalle le paquet.

**Exécuter une commande dans le venv**

```bash
uv run streamlit run main.py
uv run python script.py
uv run pytest
```

`uv run` active automatiquement le venv et exécute la commande. Vous n’avez pas besoin de faire `source .venv/bin/activate` manuellement.

**Générer un requirements.txt**

```bash
uv pip compile pyproject.toml -o requirements.txt
```

Streamlit Cloud et certaines plateformes nécessitent encore un `requirements.txt`. Cette commande génère un fichier avec toutes les dépendances et leurs versions exactes à partir de `pyproject.toml`.

**Important** : Ne modifiez jamais `requirements.txt` manuellement. Modifiez toujours `pyproject.toml` et régénérez requirements.txt avant de déployer.

### 6.4 Le fichier uv.lock

Le fichier `uv.lock` est automatiquement généré par uv. Il contient les versions exactes de toutes les dépendances, y compris les dépendances transitives.

Exemple simplifié :

```toml
[[package]]
name = "streamlit"
version = "1.30.0"
dependencies = [
    { name = "altair" },
    { name = "pandas" },
    { name = "pillow" },
    # ... plus de 30 dépendances
]

[[package]]
name = "pandas"
version = "2.1.4"
dependencies = [
    { name = "numpy" },
    { name = "python-dateutil" },
    { name = "pytz" },
]

[[package]]
name = "numpy"
version = "1.26.2"
```

Ce fichier garantit que si vous faites `uv sync` sur une autre machine, vous obtiendrez exactement `numpy==1.26.2`, même si une version 1.26.3 est sortie entre temps. **Quand mettre à jour le lock file ?**

Le lock file se met à jour automatiquement quand vous :

- Ajoutez une dépendance avec `uv add`
- Supprimez une dépendance avec `uv remove`
- Faites `uv sync` après avoir modifié manuellement `pyproject.toml`

Pour forcer une mise à jour vers les dernières versions compatibles :

```bash
uv sync --upgrade
```

### 6.5 Workflow quotidien

Scénario 1 : Vous clonez le projet pour la première fois

```bash
git clone <repository>
cd project
uv sync               # Installe tout depuis le lock file
uv run streamlit run main.py
```

Scénario 2 : Vous voulez ajouter une nouvelle bibliothèque

```bash
uv add plotly         # Ajoute plotly au projet
# Testez que tout fonctionne
git add pyproject.toml uv.lock
git commit -m "feat: add plotly for interactive charts"
```

Scénario 3 : Quelqu’un d’autre a ajouté une dépendance

```bash
git pull              # Récupère les changements (pyproject.toml et uv.lock)
uv sync               # Installe la nouvelle dépendance
```

Scénario 4 : Préparer le déploiement sur Streamlit Cloud

```bash
uv pip compile pyproject.toml -o requirements.txt
git add requirements.txt
git commit -m "chore: update requirements.txt for deployment"
git push
```

### 6.6 Différence avec pip et venv classiques

Voici un comparatif des workflows :

**Approche traditionnelle (pip + venv)** :

```bash
python -m venv .venv
source .venv/bin/activate  # ou .venv\Scripts\activate sur Windows
pip install -r requirements.txt
# Pour ajouter une dépendance :
pip install pandas
pip freeze > requirements.txt  # Attention : inclut TOUT, même pip et setuptools
```

Problèmes :

- Lent (installation de 50 paquets : 30-60 secondes)
- `pip freeze` inclut des paquets système inutiles
- Pas de distinction entre dépendances directes et transitives
- Pas de lock file robuste
- Résolution de conflits primitive

**Approche moderne (uv)** :

```bash
uv sync               # Crée le venv et installe en 2-3 secondes
uv run streamlit run main.py
# Pour ajouter une dépendance :
uv add pandas         # Met à jour pyproject.toml automatiquement
```

Avantages :

- Ultra rapide
- Fichiers propres (pyproject.toml lisible, uv.lock complet)
- Résolution de dépendances avancée
- Workflow simplifié

## 7. Automatisation avec Just

### 7.1 Qu’est-ce que Just ?

Just est un command runner moderne, écrit en Rust, qui permet de définir des commandes personnalisées pour votre projet. C’est une alternative à make, mais sans la complexité et les limitations.

Les avantages de just :

- Syntaxe simple et claire
- Fonctionne à l’identique sur Windows, Linux, macOS
- Pas de dépendance à bash ou cmd
- Permet de documenter les commandes
- Gestion des paramètres facile

### 7.2 Le fichier justfile

Le fichier `justfile` à la racine du projet contient toutes les commandes disponibles. Voici la structure du justfile généré par le template :

```yaml
# Analytics Ventes Pro - Justfile
# Compatible Windows, Linux, macOS

set windows-shell := ["powershell.exe", "-NoLogo", "-Command"]

# Variables
PYTHON_VERSION := "3.11"
PROJECT_NAME := "analytics_ventes_pro"

# Setup complet du projet
setup:
    @echo "Configuration du projet..."
    uv venv --python 3.11
    uv sync
    @echo "Setup terminé!"

# Lancement de l'application
run:
    uv run streamlit run main.py

# Mode développement
dev:
    uv run streamlit run main.py --server.runOnSave=true --server.developmentMode=true

# Synchronisation des dépendances
sync:
    uv sync

# Ajout d'une dépendance
add PACKAGE:
    uv add {{ PACKAGE }}

# Ajout d'une dépendance de dev
add-dev PACKAGE:
    uv add --dev {{ PACKAGE }}

# Formatage du code avec ruff
format:
    @echo "Formatage du code avec ruff..."
    uv run ruff format .
    @echo "Done!"

# Vérification de la qualité du code avec ruff
lint:
    @echo "Vérification du code avec ruff..."
    uv run ruff check .
    @echo "All checks passed!"

# Formatage ET vérification (combo pratique)
check: format lint

# Génération du requirements.txt
requirements:
    uv pip compile pyproject.toml -o requirements.txt

# Nettoyage (compatible toutes plateformes via Python)
clean:
    python -c "import shutil, pathlib; [shutil.rmtree(p, ignore_errors=True) for p in [pathlib.Path('.venv')] if p.exists()]; [p.unlink() for p in pathlib.Path('.').rglob('*.pyc')]; [shutil.rmtree(p, ignore_errors=True) for p in pathlib.Path('.').rglob('__pycache__')]"

# Réinstallation complète
reset: clean setup

# Tests
test:
    uv run pytest tests/ -v

# Informations
info:
    @echo "Analytics Ventes Pro"
    @echo "  Python: 3.11"
    @echo "  Auteur: Marie Martin"

# Aide
help:
    @echo "Analytics Ventes Pro - Commandes disponibles"
    @echo ""
    @echo "Principales:"
    @echo "  just setup  - Setup complet"
    @echo "  just run    - Lancer l'application"
    @echo "  just dev    - Mode développement"
    @echo ""
    @echo "Qualité du code:"
    @echo "  just format - Formater le code"
    @echo "  just lint   - Vérifier la qualité"
    @echo "  just check  - Format + Lint"
    @echo ""
    @echo "Dépendances:"
    @echo "  just sync              - Synchroniser"
    @echo "  just add PACKAGE       - Ajouter une lib"
    @echo "  just add-dev PACKAGE   - Ajouter une lib de dev"
    @echo "  just requirements      - Générer requirements.txt"
    @echo ""
    @echo "Maintenance:"
    @echo "  just clean - Nettoyer"
    @echo "  just reset - Réinstaller"
    @echo "  just test  - Tests"

# Commande par défaut
default: help
```

### 7.3 Utilisation des commandes

Pour voir toutes les commandes disponibles :

```bash
just
# ou
just help
```

**Commandes principales**

```bash
just setup       # Configuration initiale du projet
just run         # Lance l'application Streamlit
just dev         # Lance en mode développement avec auto-reload
```

**Qualité de code**

```bash
just format      # Formate tout le code avec Ruff
just lint        # Vérifie le code (erreurs, style, imports)
just check       # Formate puis vérifie (combo recommandé avant commit)
```

**Gestion des dépendances**

```bash
just sync                  # Synchronise les dépendances depuis pyproject.toml
just add pandas            # Ajoute pandas comme dépendance
just add-dev pytest        # Ajoute pytest comme dépendance de dev
just requirements          # Génère requirements.txt pour le déploiement
```

**Maintenance**

```bash
just clean       # Supprime .venv, __pycache__, *.pyc
just reset       # Clean puis setup (réinstallation complète)
just test        # Lance les tests avec pytest
just info        # Affiche les informations du projet
```

### 7.4 Commandes avec paramètres

Certaines commandes acceptent des paramètres. Dans le justfile, les paramètres sont définis après le nom de la commande :

```makefile
add PACKAGE:
    uv add {{ PACKAGE }}
```

Utilisation :

```bash
just add plotly
just add "pandas>=2.0.0"
just add-dev mypy
```

Les accolades `{{ PACKAGE }}` sont remplacées par la valeur que vous passez.

### 7.5 Enchaînement de commandes

Just permet d’enchaîner des commandes. Par exemple, la commande `check` exécute d’abord `format` puis `lint` :

```
check: format lint
```

La commande `reset` exécute d’abord `clean` puis `setup` :

```
reset: clean setup
```

### 7.6 Compatibilité multi-plateformes

Le justfile du template est conçu pour fonctionner à l’identique sur Windows, Linux et macOS.

La ligne `set windows-shell := ["powershell.exe", "-NoLogo", "-Command"]` configure Just pour utiliser PowerShell sur Windows au lieu de cmd.exe.

Pour les commandes complexes qui diffèrent entre plateformes (comme la suppression de fichiers), le template utilise Python qui est garanti d’être installé :

```yaml
clean:
    python -c "import shutil, pathlib; ..."
```

Au lieu de :

```bash
# Ne fonctionne que sur Linux/macOS
rm -rf .venv __pycache__

# Ne fonctionne que sur Windows
del /s /q .venv __pycache__
```

### 7.7 Workflow quotidien avec Just

Démarrage d’un projet cloné :

```bash
just setup      # Configure l'environnement
just run        # Lance l'app
```

Développement :

```bash
just dev        # Lance avec auto-reload
# Faites vos modifications dans VS Code
# L'app se recharge automatiquement
```

Avant de committer :

```bash
just check      # Formate et vérifie le code
git add .
git commit -m "feat: nouvelle fonctionnalité"
```

Ajouter une bibliothèque :

```bash
just add scikit-learn
# Testez votre code
just check
git add pyproject.toml uv.lock
git commit -m "feat: add ML capabilities"
```

Préparer le déploiement :

```bash
just requirements
git add requirements.txt
git commit -m "chore: update requirements for deployment"
git push
```

## 8. Système de Thèmes

### 8.1 Les quatre thèmes prédéfinis

StreamlitTurbo inclut quatre thèmes professionnels complets, chacun optimisé pour un cas d’usage particulier.

**Dark (Spotify style)** - Thème sombre moderne

Inspiré de l’interface Spotify, ce thème utilise un fond noir profond avec des accents vert vif. Idéal pour les applications analytics utilisées en soirée ou dans des environnements sombres.

Couleurs principales :

- Couleur primaire (accents, liens) : `#1ed760` (vert Spotify)
- Fond principal : `#2a2a2a` (gris très sombre)
- Fond secondaire : `#121212` (noir profond)
- Texte : `#ffffff` (blanc)

Usage recommandé : Dashboards analytics, applications de monitoring, outils de visualisation de données utilisés en environnement sombre.

**Light (Éclair style)** - Thème clair chaleureux

Un thème lumineux avec des tons chauds et apaisants. Le fond crème associé à des accents terracotta crée une atmosphère élégante et professionnelle.

Couleurs principales :

- Couleur primaire : `#cb785c` (terracotta)
- Fond principal : `#fdfdf8` (blanc cassé chaud)
- Fond secondaire : `#ecebe3` (beige clair)
- Texte : `#3d3a2a` (brun foncé)

Usage recommandé : Applications RH, outils de reporting, dashboards pour présentations clients.

**Blue (Corporate)** - Thème corporate professionnel Le thème corporate classique avec des bleus professionnels. Parfait pour les applications d’entreprise qui doivent projeter sérieux et fiabilité.

Couleurs principales :

- Couleur primaire : `#0066cc` (bleu corporate)
- Fond principal : `#f5f7fa` (gris-bleu très clair)
- Fond secondaire : `#e8edf3` (gris-bleu clair)
- Texte : `#1a1a2e` (bleu-noir)

Usage recommandé : Applications finance, outils BI pour dirigeants, dashboards compliance, reporting réglementaire.

**Green (Nature)** - Thème vert moderne

Un thème centré sur des verts naturels, évoquant la croissance et la durabilité. Idéal pour les applications orientées environnement ou santé.

Couleurs principales :

- Couleur primaire : `#059669` (vert émeraude)
- Fond principal : `#f8faf9` (blanc légèrement vert)
- Fond secondaire : `#e6f2ed` (vert pastel très clair)
- Texte : `#1e3a2e` (vert très foncé)

Usage recommandé : Applications environnementales, dashboards santé/bien-être, outils de monitoring écologique.

### 8.2 Anatomie d’un thème

Chaque thème dans `.streamlit/config.toml` définit de nombreux paramètres. Voici les sections principales :

**Couleurs de base**

```toml
[theme]
base = "dark"                           # ou "light"
primaryColor = "#1ed760"                # Couleur des boutons, checkbox, slider
backgroundColor = "#2a2a2a"             # Fond de la page principale
secondaryBackgroundColor = "#121212"    # Fond des containers, cards
textColor = "#ffffff"                   # Couleur du texte
linkColor = "#1ed760"                   # Couleur des liens
borderColor = "#7c7c7c"                 # Couleur des bordures
codeBackgroundColor = "#121212"         # Fond des blocs de code
```

**Polices**

```toml
font = "Lato"                           # Police du corps de texte
headingFont = "Poppins"                 # Police des titres
codeFont = "SpaceMono"                  # Police du code (monospace)
codeFontSize = "0.75rem"                # Taille du code
```

**Tailles des titres**

```toml
headingFontSizes = ["3rem", "2.5rem", "2.25rem", "2rem", "1.5rem"]
# Correspond à h1, h2, h3, h4, h5
```

**Poids des titres**

```toml
headingFontWeights = [600, 500, 500, 500, 500, 500]
# h1 est SemiBold (600), les autres sont Medium (500)
```

**Formes et rayons**

```toml
baseRadius = "0.3rem"                   # Rayon de base pour les éléments
buttonRadius = "full"                   # Rayon des boutons ("full" = arrondi complet)
showWidgetBorder = true                 # Afficher les bordures des widgets
showSidebarBorder = true                # Afficher la bordure de la sidebar
```

**Couleurs des graphiques**

```toml
chartCategoricalColors = ["#ffc862", "#2d46b9", "#b49bc8"]
# Palette par défaut pour les graphiques Altair/Vega-Lite
```

**Thème de la sidebar**

La sidebar peut avoir son propre sous-thème :

```toml
[theme.sidebar]
backgroundColor = "#121212"
secondaryBackgroundColor = "#000000"
codeBackgroundColor = "#2a2a2a"
borderColor = "#696969"
headingFontSizes = ["1.6rem", "1.4rem", "1.2rem"]
dataframeHeaderBackgroundColor = "#1a1a1a"
```

### 8.3 Personnaliser un thème existant

Pour personnaliser un thème, éditez `.streamlit/config.toml` dans votre projet généré.

Exemple : Vous voulez changer la couleur primaire du thème Dark pour un bleu :

1. Ouvrez `.streamlit/config.toml`
2. Localisez la section du thème Dark :

```toml
{% if streamlit_theme == "dark" %}
# Theme Dark - Style Spotify
[theme]
base = "dark"
primaryColor = "#1ed760"  # <-- Cette ligne
```

3. Remplacez par votre couleur :

```toml
primaryColor = "#00b4d8"  # Bleu cyan
```

4. Sauvegardez et rechargez l’application (avec `just run`, elle se recharge automatiquement grâce à `runOnSave = true`)

### 8.4 Créer un thème complètement custom

Si aucun des quatre thèmes ne vous convient, vous pouvez créer le vôtre from scratch.

Étape 1 : Choisissez votre palette de couleurs

Utilisez des outils comme :

- https://coolors.co/ : générateur de palettes
- https://paletton.com/ : roue chromatique
- https://material.io/design/color : outil Material Design

Définissez au minimum :

- Une couleur primaire (accents)
- Un fond principal
- Un fond secondaire (légèrement différent du principal)
- Une couleur de texte (contraste suffisant avec les fonds)

Étape 2 : Modifiez le bloc [theme] dans config.toml

```toml
[theme]
base = "light"  # Choisissez "light" ou "dark" comme base
primaryColor = "#e63946"              # Rouge vif
backgroundColor = "#f1faee"           # Blanc cassé bleuté
secondaryBackgroundColor = "#a8dadc"  # Bleu pâle
textColor = "#1d3557"                 # Bleu marine très foncé
linkColor = "#457b9d"                 # Bleu moyen
borderColor = "#a8dadc"               # Bleu pâle
codeBackgroundColor = "#a8dadc"       # Bleu pâle
font = "Lato"
headingFont = "Poppins"
```

Étape 3 : Testez et ajustez

Lancez l’application et vérifiez :

- Le contraste texte/fond (lisibilité)
- L’harmonie des couleurs
- La visibilité des boutons et liens
- L’apparence des graphiques

Étape 4 : Ajustez les détails

Affinez les rayons, tailles de police, poids de titres selon vos préférences.

### 8.5 Polices personnalisées

Le template utilise des polices custom (Poppins et Lato) stockées dans `static/fonts/`.

Pour ajouter vos propres polices :

Étape 1 : Ajoutez les fichiers .ttf ou .otf dans `static/fonts/`

Étape 2 : Déclarez-les dans config.toml

```toml
[[theme.fontFaces]]
family = "MaPolice"
url = "app/static/fonts/MaPolice-Regular.ttf"
style = "normal"
weight = 400

[[theme.fontFaces]]
family = "MaPolice"
url = "app/static/fonts/MaPolice-Bold.ttf"
style = "normal"
weight = 700
```

Étape 3 : Utilisez-les dans le thème

```toml
[theme]
font = "MaPolice"
headingFont = "MaPolice"
```

**Note importante** : Le chemin des polices utilise le préfixe `app/` car Streamlit sert les fichiers statiques avec ce préfixe quand `enableStaticServing = true`.

### 8.6 Mode sombre/clair automatique

Streamlit supporte le thème automatique qui suit les préférences système de l’utilisateur.

Pour l’activer, au lieu de définir toutes les couleurs, utilisez simplement :

```toml
[theme]
base = "auto"
font = "Lato"
headingFont = "Poppins"
```

Streamlit appliquera automatiquement un thème sombre si l’OS de l’utilisateur est en mode sombre, et un thème clair sinon.

## 9. Composants Réutilisables

### 9.1 Philosophie des composants

Le template StreamlitTurbo inclut une bibliothèque de composants réutilisables organisés dans `src/{project_slug}/components/`. Ces composants suivent le principe DRY (Don’t Repeat Yourself) : écrivez le code une fois, utilisez-le partout.

Chaque composant est une fonction Python qui encapsule une partie de l’interface utilisateur. Au lieu de copier-coller du code Streamlit dans chaque page, vous importez et appelez le composant.

Avantages :

- **Cohérence** : Tous les graphiques ont le même style
- **Maintenabilité** : Modifier un composant met à jour toute l’application
- **Productivité** : Créer de nouvelles pages devient très rapide
- **Testabilité** : Les composants isolés sont faciles à tester

### 9.2 Le composant charts.py

Le fichier `charts.py` contient des fonctions pour créer des graphiques Plotly personnalisés. Voici les composants inclus :

**create_line_chart()** - Graphique linéaire

```python
def create_line_chart(
    data: pd.DataFrame,
    x_col: str,
    y_col: str,
    title: str = "Graphique linéaire",
    color: str = "#FF6B6B",
    height: int = 400
) -> go.Figure:
    """
    Crée un graphique linéaire personnalisé.

    Args:
        data: DataFrame contenant les données
        x_col: Nom de la colonne pour l'axe X
        y_col: Nom de la colonne pour l'axe Y
        title: Titre du graphique
        color: Couleur de la ligne
        height: Hauteur du graphique

    Returns:
        Figure Plotly
    """
```

Utilisation dans une page :

```python
from analytics_ventes_pro.components.charts import create_line_chart

# Créer le graphique
fig = create_line_chart(
    data=df,
    x_col='date',
    y_col='sales',
    title="Évolution des ventes",
    color='#1ed760',
    height=400
)

# L'afficher
st.plotly_chart(fig, use_container_width=True)
```

**create_bar_chart()** - Graphique en barres

```python
def create_bar_chart(
    data: pd.DataFrame,
    x_col: str,
    y_col: str,
    title: str = "Graphique en barres",
    color: str = "#4ECDC4",
    height: int = 400
) -> go.Figure:
```

**create_pie_chart()** - Graphique circulaire

```python
def create_pie_chart(
    data: pd.DataFrame,
    names_col: str,
    values_col: str,
    title: str = "Graphique circulaire",
    height: int = 400
) -> go.Figure:
```

**create_scatter_plot()** - Nuage de points

```python
def create_scatter_plot(
    data: pd.DataFrame,
    x_col: str,
    y_col: str,
    size_col: Optional[str] = None,
    color_col: Optional[str] = None,
    title: str = "Nuage de points",
    height: int = 400
) -> go.Figure:
```

Supporte les options de taille (size) et de couleur (color) pour des visualisations multidimensionnelles.

**create_multi_line_chart()** - Graphique multi-lignes

```python
def create_multi_line_chart(
    data: pd.DataFrame,
    x_col: str,
    y_cols: List[str],
    title: str = "Graphique multi-lignes",
    height: int = 400
) -> go.Figure:
```

Affiche plusieurs séries de données sur le même graphique.

**create_heatmap()** - Carte de chaleur

```python
def create_heatmap(
    data: pd.DataFrame,
    title: str = "Carte de chaleur",
    height: int = 400
) -> go.Figure:
```

Génère automatiquement la matrice de corrélation des colonnes numériques.

**create_gauge_chart()** - Jauge

```python
def create_gauge_chart(
    value: float,
    title: str = "Indicateur",
    min_val: float = 0,
    max_val: float = 100,
    height: int = 300
) -> go.Figure:
```

Utile pour afficher des KPIs ou des pourcentages de complétion.

**create_comparison_chart()** - Comparaison

```python
def create_comparison_chart(
    data1: pd.DataFrame,
    data2: pd.DataFrame,
    x_col: str,
    y_col: str,
    label1: str = "Série 1",
    label2: str = "Série 2",
    title: str = "Comparaison",
    height: int = 400
) -> go.Figure:
```

Affiche deux séries côte à côte pour comparaison visuelle.

**generate_sample_data()** - Génération de données

```python
def generate_sample_data(n_points: int = 100) -> pd.DataFrame:
    """Génère des données d'exemple pour tester les graphiques."""
```

Crée un DataFrame avec des colonnes de ventes, visites, taux de conversion, etc. Utile pour prototyper rapidement sans données réelles.

### 9.3 Le composant footer.py

Le composant footer affiche des informations en bas de page de manière consistante sur toutes les pages.

```python
from analytics_ventes_pro.components.footer import render_footer

def render_footer():
    """Affiche le footer avec informations."""

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.caption(f":material/copyright: 2024 Analytics Ventes Pro | v1.0.0")

    with col2:
        st.caption(f":material/code: Développé par Marie Martin")

    with col3:
        st.caption(f":material/calendar_today: {datetime.now().strftime('%d/%m/%Y %H:%M')}")
```

Utilisation dans n’importe quelle page :

```python
from analytics_ventes_pro.components.footer import render_footer

def main():
    st.title("Ma Page")
    # ... contenu de la page ...

    render_footer()  # Footer en fin de page
```

### 9.4 Le composant sidebar.py

Le composant sidebar contient deux fonctions :

**render_sidebar()** - Sidebar complète

```python
from analytics_ventes_pro.components.sidebar import render_sidebar

render_sidebar()
```

Affiche une sidebar avec :

- Logo et nom de l’application
- Navigation
- Informations de session (utilisateur, durée)
- Métriques rapides
- Actions rapides (actualisation, export, déconnexion)
- Section d’aide

**render_mini_sidebar()** - Sidebar minimaliste

```python
from analytics_ventes_pro.components.sidebar import render_mini_sidebar

render_mini_sidebar()
```

Version simplifiée pour les pages où vous ne voulez pas toute l’interface.

**Note sur la navigation** : Le template utilise la navigation top par défaut (`st.navigation()` avec `position="top"`). La sidebar est désactivée dans `main.py` avec `initial_sidebar_state="collapsed"`. Si vous voulez utiliser le composant sidebar, changez cette valeur à `"expanded"` dans `st.set_page_config()`.

### 9.5 Le module helpers.py

Le fichier `utils/helpers.py` contient plus de 50 fonctions utilitaires pour les tâches courantes.

**Formatage de nombres**

```python
from analytics_ventes_pro.utils.helpers import format_number, format_percentage

# Formater un nombre avec séparateurs
prix = format_number(1234567, prefix="€")  # "€1 234 567"

# Formater un pourcentage
taux = format_percentage(0.1542, decimals=2)  # "15.42%"
```

**Opérations mathématiques sécurisées**

```python
from analytics_ventes_pro.utils.helpers import safe_divide, calculate_growth_rate

# Division sans erreur si dénominateur = 0
resultat = safe_divide(100, 0, default=0.0)  # Retourne 0.0

# Calculer un taux de croissance
croissance = calculate_growth_rate(current=150, previous=100)  # 0.5 (50%)
```

**Manipulation de DataFrames**

```python
from analytics_ventes_pro.utils.helpers import filter_dataframe

# Filtrer un DataFrame
filtres = {
    'category': ['A', 'B'],
    'year': 2024
}
df_filtré = filter_dataframe(df, filtres)
```

**Génération de palettes de couleurs**

```python
from analytics_ventes_pro.utils.helpers import generate_color_palette

# Générer 5 couleurs harmonieuses
couleurs = generate_color_palette(5, palette="warm")
# ['#FF6B6B', '#FFA07A', '#FFD700', '#FF7F50', '#FF69B4']
```

**Cache de données**

```python
from analytics_ventes_pro.utils.helpers import cache_data, get_cached_data

# Mettre en cache
cache_data(key='mes_donnees', data=df, ttl=3600)  # 1 heure

# Récupérer du cache
df = get_cached_data('mes_donnees')
if df is None:
    # Données expirées ou inexistantes, recharger
    df = load_data()
```

**Export de données**

```python
from analytics_ventes_pro.utils.helpers import export_to_csv, create_download_link

# Exporter en CSV
csv_string = export_to_csv(df, filename="export.csv")

# Créer un bouton de téléchargement
create_download_link(csv_string, "export.csv", "text/csv")
```

**Validation**

```python
from analytics_ventes_pro.utils.helpers import validate_email

if validate_email("user@example.com"):
    print("Email valide")
```

**Logging des actions utilisateur**

```python
from analytics_ventes_pro.utils.helpers import log_user_action

log_user_action("download_report", details={'format': 'csv', 'rows': 1000})
```

Les logs sont stockés dans `st.session_state.user_actions` et limités aux 100 dernières actions.

**Classe DataProcessor**

Une classe utilitaire pour le traitement de données :

```python
from analytics_ventes_pro.utils.helpers import DataProcessor

# Nettoyer un DataFrame (supprimer doublons)
df_clean = DataProcessor.clean_dataframe(df)

# Agréger des données
df_agg = DataProcessor.aggregate_data(
    df,
    group_by='category',
    agg_func='sum'
)
```

**Décorateur timer**

Mesure le temps d’exécution d’une fonction et affiche dans la sidebar :

```python
from analytics_ventes_pro.utils.helpers import timer

@timer
def fonction_longue():
    # ... opérations ...
    return resultat

# Affichera dans la sidebar : " fonction_longue: 2.341s"
```

### 9.6 Utilisation avancée des composants

**Combiner plusieurs composants**

```python
from analytics_ventes_pro.components.charts import create_line_chart, create_bar_chart
from analytics_ventes_pro.components.footer import render_footer
from analytics_ventes_pro.utils.helpers import format_number

def main():
    st.title("Dashboard Complet")

    # KPIs avec formatage
    col1, col2 = st.columns(2)
    with col1:
        st.metric("CA Total", format_number(ventes_total, prefix="€"))
    with col2:
        st.metric("Clients", format_number(nb_clients))

    # Graphiques
    col1, col2 = st.columns(2)
    with col1:
        fig_line = create_line_chart(df, 'date', 'sales')
        st.plotly_chart(fig_line, use_container_width=True)

    with col2:
        fig_bar = create_bar_chart(df_cat, 'category', 'total')
        st.plotly_chart(fig_bar, use_container_width=True)

    # Footer
    render_footer()
```

**Personnaliser un composant**

Si vous voulez modifier un composant pour un usage spécifique, vous avez deux options :

Option 1 : Passer des paramètres

Tous les composants acceptent des paramètres de personnalisation (couleur, hauteur, titre). Utilisez-les.

Option 2 : Créer une variante

Créez une nouvelle fonction dans le même fichier qui appelle le composant de base avec des paramètres prédéfinis :

```python
# Dans charts.py
def create_sales_chart(data: pd.DataFrame, x_col: str, y_col: str) -> go.Figure:
    """Graphique de ventes avec style prédéfini."""
    return create_line_chart(
        data, x_col, y_col,
        title="Évolution des Ventes",
        color="#1ed760",
        height=500
    )
```

## 10. Créer un Composant Custom

Cette section détaille comment créer vos propres composants réutilisables from scratch.

### 10.1 Anatomie d’un composant Streamlit

Un composant Streamlit est simplement une fonction Python qui appelle des fonctions Streamlit (st.something) et retourne éventuellement un résultat.

Structure de base :

```python
def mon_composant(parametre1: type, parametre2: type = valeur_default):
    """
    Docstring expliquant ce que fait le composant.

    Args:
        parametre1: Description
        parametre2: Description

    Returns:
        Description de ce qui est retourné (ou None)
    """
    # Code du composant
    st.write("Hello from composant")
```

### 10.2 Exemple : Créer un composant de carte KPI

Créons un composant qui affiche une carte KPI stylisée avec icône, valeur, delta et graphique sparkline.

Étape 1 : Créer le fichier

Créez `src/{project_slug}/components/kpi_card.py` :

```python
"""
Composant KPI Card - Carte KPI stylisée avec graphique sparkline
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from typing import Optional, List

def create_kpi_card(
    title: str,
    value: float,
    delta: Optional[float] = None,
    delta_type: str = "percentage",
    icon: str = ":material/trending_up:",
    sparkline_data: Optional[List[float]] = None,
    prefix: str = "",
    suffix: str = "",
    help_text: Optional[str] = None
) -> None:
    """
    Affiche une carte KPI complète avec graphique sparkline.

    Args:
        title: Titre du KPI (ex: "Chiffre d'affaires")
        value: Valeur actuelle du KPI
        delta: Variation par rapport à la période précédente
        delta_type: Type de delta ("percentage" ou "absolute")
        icon: Icône Material Design
        sparkline_data: Liste de valeurs pour le graphique sparkline
        prefix: Préfixe de la valeur (ex: "€")
        suffix: Suffixe de la valeur (ex: "K", "M")
        help_text: Texte d'aide au survol
    """

    # Container avec style personnalisé
    with st.container(border=True):
        # Ligne 1 : Icône + Titre
        col1, col2 = st.columns([1, 5])
        with col1:
            st.markdown(f"<h1 style='font-size: 2.5rem; margin: 0;'>{icon}</h1>",
                       unsafe_allow_html=True)
        with col2:
            if help_text:
                st.markdown(f"**{title}** :grey_question:")
                st.caption(help_text)
            else:
                st.markdown(f"**{title}**")

        # Ligne 2 : Valeur principale
        formatted_value = f"{prefix}{value:,.0f}{suffix}".replace(',', ' ')
        st.markdown(f"<h2 style='margin: 0.5rem 0;'>{formatted_value}</h2>",
                   unsafe_allow_html=True)

        # Ligne 3 : Delta si fourni
        if delta is not None:
            if delta_type == "percentage":
                delta_text = f"{delta:+.1f}%"
            else:
                delta_text = f"{delta:+,.0f}".replace(',', ' ')

            color = "green" if delta > 0 else "red"
            arrow = "↑" if delta > 0 else "↓"

            st.markdown(
                f"<span style='color: {color}; font-size: 1.2rem;'>"
                f"{arrow} {delta_text}</span>",
                unsafe_allow_html=True
            )

        # Ligne 4 : Sparkline si données fournies
        if sparkline_data:
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                y=sparkline_data,
                mode='lines',
                line=dict(color='#1ed760', width=2),
                fill='tozeroy',
                fillcolor='rgba(30, 215, 96, 0.2)',
                hovertemplate='Valeur: %{y}<extra></extra>'
            ))

            fig.update_layout(
                height=80,
                margin=dict(l=0, r=0, t=0, b=0),
                xaxis=dict(visible=False),
                yaxis=dict(visible=False),
                showlegend=False,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)'
            )

            st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

def demo_kpi_card():
    """Fonction de démonstration du composant."""
    st.title("Démonstration KPI Card")

    # Exemple 1 : KPI simple
    st.subheader("KPI Simple")
    col1, col2, col3 = st.columns(3)

    with col1:
        create_kpi_card(
            title="Chiffre d'Affaires",
            value=1234567,
            delta=12.5,
            icon=":material/paid:",
            prefix="€",
            help_text="CA total sur le mois en cours"
        )

    with col2:
        create_kpi_card(
            title="Nouveaux Clients",
            value=342,
            delta=-5.2,
            icon=":material/person_add:",
            help_text="Clients acquis ce mois"
        )

    with col3:
        create_kpi_card(
            title="Taux de Conversion",
            value=4.8,
            delta=0.3,
            icon=":material/conversion_path:",
            suffix="%",
            help_text="Pourcentage de visiteurs convertis"
        )

    # Exemple 2 : KPI avec sparkline
    st.subheader("KPI avec Sparkline")

    import numpy as np
    sparkline_data = list(np.random.randint(800, 1200, 30))

    col1, col2 = st.columns(2)

    with col1:
        create_kpi_card(
            title="Ventes Quotidiennes",
            value=1050,
            delta=8.3,
            icon=":material/shopping_cart:",
            prefix="€",
            suffix="K",
            sparkline_data=sparkline_data,
            help_text="Évolution sur 30 jours"
        )

    with col2:
        visits_data = list(np.random.randint(400, 600, 30))
        create_kpi_card(
            title="Visiteurs",
            value=532,
            delta=-2.1,
            icon=":material/visibility:",
            sparkline_data=visits_data,
            help_text="Visiteurs uniques quotidiens"
        )

if __name__ == "__main__":
    # Pour tester le composant directement
    st.set_page_config(page_title="Test KPI Card", layout="wide")
    demo_kpi_card()
```

Étape 2 : Utiliser le composant dans une page

```python
# Dans src/{project_slug}/pages/1_home.py
from analytics_ventes_pro.components.kpi_card import create_kpi_card
import numpy as np

def main():
    st.title("Dashboard Principal")

    # Créer une ligne de KPIs
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        sparkline_ca = list(np.random.randint(900, 1100, 30))
        create_kpi_card(
            title="CA Mensuel",
            value=2456789,
            delta=15.2,
            icon=":material/paid:",
            prefix="€",
            sparkline_data=sparkline_ca
        )

    with col2:
        create_kpi_card(
            title="Commandes",
            value=1523,
            delta=8.5,
            icon=":material/shopping_bag:"
        )

    # ... autres KPIs ...
```

Étape 3 : Tester le composant

Pour tester votre composant de manière isolée :

```bash
uv run streamlit run src/analytics_ventes_pro/components/kpi_card.py
```

Le bloc `if __name__ == "__main__"` dans le fichier s’exécutera et affichera la fonction de démonstration.

### 10.3 Exemple : Créer un composant de filtre de dates

Créons un composant réutilisable pour filtrer des données par période.

```python
"""
Composant Date Range Filter - Filtrage par période
"""

import streamlit as st
from datetime import datetime, timedelta
from typing import Tuple
import pandas as pd
def date_range_filter(
    key_prefix: str = "date_filter",
    default_range: str = "30d",
    show_presets: bool = True
) -> Tuple[datetime, datetime]:
    """
    Affiche un sélecteur de période avec presets.

    Args:
        key_prefix: Préfixe pour les clés session_state
        default_range: Période par défaut ("7d", "30d", "90d", "1y", "custom")
        show_presets: Afficher les boutons de périodes prédéfinies

    Returns:
        Tuple (date_début, date_fin)
    """

    # Calculer les dates par défaut
    today = datetime.now().date()

    if default_range == "7d":
        start_default = today - timedelta(days=7)
    elif default_range == "30d":
        start_default = today - timedelta(days=30)
    elif default_range == "90d":
        start_default = today - timedelta(days=90)
    elif default_range == "1y":
        start_default = today - timedelta(days=365)
    else:
        start_default = today - timedelta(days=30)

    # Initialiser l'état
    if f"{key_prefix}_mode" not in st.session_state:
        st.session_state[f"{key_prefix}_mode"] = default_range

    # Presets si demandés
    if show_presets:
        st.write("**Période rapide**")
        cols = st.columns(5)

        presets = {
            "7 jours": "7d",
            "30 jours": "30d",
            "90 jours": "90d",
            "1 an": "1y",
            "Custom": "custom"
        }

        for col, (label, value) in zip(cols, presets.items()):
            with col:
                if st.button(
                    label,
                    key=f"{key_prefix}_btn_{value}",
                    use_container_width=True,
                    type="primary" if st.session_state[f"{key_prefix}_mode"] == value else "secondary",
                ):
                    st.session_state[f"{key_prefix}_mode"] = value
                    st.rerun()

    # Sélecteurs de dates si mode custom
    if st.session_state[f"{key_prefix}_mode"] == "custom":
        st.write("**Période personnalisée**")
        col1, col2 = st.columns(2)

        with col1:
            start_date = st.date_input(
                "Date début",
                value=start_default,
                key=f"{key_prefix}_start"
            )

        with col2:
            end_date = st.date_input(
                "Date fin",
                value=today,
                key=f"{key_prefix}_end"
            )
    else:
        # Calculer les dates selon le preset
        mode = st.session_state[f"{key_prefix}_mode"]

        if mode == "7d":
            start_date = today - timedelta(days=7)
        elif mode == "30d":
            start_date = today - timedelta(days=30)
        elif mode == "90d":
            start_date = today - timedelta(days=90)
        else:  # 1y
            start_date = today - timedelta(days=365)

        end_date = today

    # Afficher la période sélectionnée
    st.caption(f"Période: {start_date.strftime('%d/%m/%Y')} → {end_date.strftime('%d/%m/%Y')}")

    # Convertir en datetime pour compatibilité
    start_datetime = datetime.combine(start_date, datetime.min.time())
    end_datetime = datetime.combine(end_date, datetime.max.time())

    return start_datetime, end_datetime

def filter_dataframe_by_dates(
    df: pd.DataFrame,
    date_column: str,
    start_date: datetime,
    end_date: datetime
) -> pd.DataFrame:
    """
    Filtre un DataFrame par dates.

    Args:
        df: DataFrame à filtrer
        date_column: Nom de la colonne date
        start_date: Date début
        end_date: Date fin

    Returns:
        DataFrame filtré
    """
    mask = (df[date_column] >= start_date) & (df[date_column] <= end_date)
    return df[mask].copy()

def demo_date_filter():
    """Démonstration du composant."""
    st.title(" Démonstration Date Range Filter")

    # Générer des données d'exemple
    dates = pd.date_range(start='2023-01-01', end='2024-12-31', freq='D')
    df = pd.DataFrame({
        'date': dates,
        'value': np.random.randint(100, 1000, len(dates))
    })

    st.subheader("Filtre de période")

    # Utiliser le composant
    start, end = date_range_filter(key_prefix="demo")

    # Filtrer les données
    df_filtered = filter_dataframe_by_dates(df, 'date', start, end)

    # Afficher les résultats
    st.subheader("Données filtrées")
    st.write(f"Nombre de lignes: {len(df_filtered)}")

    # Graphique
    import plotly.express as px
    fig = px.line(df_filtered, x='date', y='value', title="Évolution")
    st.plotly_chart(fig, use_container_width=True)
    # Tableau
    with st.expander("Voir les données"):
        st.dataframe(df_filtered, use_container_width=True)

if __name__ == "__main__":
    import numpy as np
    st.set_page_config(page_title="Test Date Filter", layout="wide")
    demo_date_filter()
```

Utilisation dans une page :

```python
from analytics_ventes_pro.components.date_filter import date_range_filter, filter_dataframe_by_dates

def main():
    st.title("Dashboard Ventes")

    # Filtre de dates
    start_date, end_date = date_range_filter(key_prefix="sales_filter")

    # Filtrer les données
    df_filtered = filter_dataframe_by_dates(df, 'date', start_date, end_date)

    # Utiliser les données filtrées
    st.metric("Ventes période", f"€{df_filtered['sales'].sum():,.0f}")
```

### 10.4 Bonnes pratiques pour créer des composants

**1. Documenter avec des docstrings**

Chaque fonction composant doit avoir une docstring complète avec Args et Returns. Utilisez le format Google Style ou NumPy Style.

**2. Utiliser le type hinting**

Spécifiez les types des paramètres et du retour. Cela aide l’autocomplétion et détecte les erreurs.

```python
def mon_composant(data: pd.DataFrame, title: str = "Default") -> go.Figure:
    ...
```

**3. Valeurs par défaut raisonnables**

Tous les paramètres optionnels doivent avoir des valeurs par défaut qui fonctionnent dans la majorité des cas.

**4. Paramètres de personnalisation**

Exposez les paramètres que l’utilisateur voudra probablement changer (couleur, taille, titre) mais gardez des defaults sensibles.

**5. Gestion d’erreurs**

Validez les entrées et gérez les cas limites.

```python
def mon_composant(value: float):
    if value < 0:
        st.error("La valeur doit être positive")
        return

    if pd.isna(value):
        st.warning("Valeur manquante")
        return

    # Code normal
```

**6. Fonction de démonstration**

Incluez toujours une fonction `demo_*()` et un bloc `if __name__ == "__main__"` pour tester le composant isolément.

**7. Gestion de l’état**

Si votre composant utilise `st.session_state`, utilisez un paramètre `key_prefix` pour éviter les collisions de clés.

```python
def mon_composant(key_prefix: str = "comp"):
    if f"{key_prefix}_data" not in st.session_state:
        st.session_state[f"{key_prefix}_data"] = []
```

**8. Compatibilité layout**

Vos composants doivent fonctionner dans des colonnes, containers, expanders, etc. Évitez les `st.set_page_config()` dans les composants.

**9. Performance**

Si le composant fait des calculs lourds, utilisez `@st.cache_data` :

```python
@st.cache_data
def _compute_expensive_thing(data):
    # Calcul lourd
    return result

def mon_composant(data: pd.DataFrame):
    result = _compute_expensive_thing(data)
    st.write(result)
```

**10. Organisation des fichiers**

Un composant par fichier si le composant est complexe. Plusieurs petits composants liés peuvent partager un fichier.

## 11. Déploiement avec Docker Compose

### 11.1 Pourquoi Docker ?

Docker permet de packager votre application Streamlit avec toutes ses dépendances dans un container isolé et portable. Les avantages :

- **Reproductibilité** : L’application fonctionne à l’identique partout (dev, staging, prod)

- **Isolation** : Pas de conflit avec d’autres applications Python sur le serveur

- **Déploiement simplifié** : Un seul container à déployer au lieu de gérer Python, pip, etc.

- **Scalabilité** : Facile de lancer plusieurs instances Docker Compose va plus loin en permettant de gérer plusieurs services (application + base de données + cache Redis, par exemple) avec un seul fichier de configuration.

### 11.2 Créer le Dockerfile

Créez un fichier `Dockerfile` à la racine de votre projet :

```dockerfile
# Utiliser une image Python officielle comme base
FROM python:3.11-slim

# Définir le répertoire de travail dans le container
WORKDIR /app

# Installer uv pour la gestion des dépendances
RUN pip install --no-cache-dir uv

# Copier les fichiers de dépendances
COPY pyproject.toml uv.lock ./

# Installer les dépendances de production uniquement
RUN uv pip install --system --no-cache -r pyproject.toml

# Copier tout le code source
COPY . .

# Exposer le port Streamlit (8501 par défaut)
EXPOSE 8501

# Variable d'environnement pour désactiver le file watcher
# (pas nécessaire en production)
ENV STREAMLIT_SERVER_WATCH_FOR_CHANGES=false

# Healthcheck pour vérifier que l'app fonctionne
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl --fail http://localhost:8501/_stcore/health || exit 1

# Installer curl pour le healthcheck
RUN apt-get update && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

# Commande pour lancer l'application
CMD ["streamlit", "run", "main.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### 11.3 Créer le docker-compose.yml

Créez un fichier `docker-compose.yml` à la racine :

```yaml
version: '3.8'

services:
  # Service principal : Application Streamlit
  streamlit:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: analytics_ventes_pro
    ports:
      - "8501:8501"  # Mapper le port 8501 du container vers l'hôte
    volumes:
      # Monter le dossier data pour persister les données
      - ./data:/app/data
      # Monter le fichier de config pour pouvoir le modifier sans rebuild
      - ./.streamlit/config.toml:/app/.streamlit/config.toml:ro
    environment:
      # Variables d'environnement pour l'application
      - STREAMLIT_SERVER_PORT=8501
      - STREAMLIT_SERVER_ADDRESS=0.0.0.0
      - STREAMLIT_BROWSER_GATHER_USAGE_STATS=false
    restart: unless-stopped
    # Limites de ressources
    deploy:
      resources:
        limits:
          cpus: '2.0'
          memory: 2G
        reservations:
          cpus: '0.5'
          memory: 512M
    healthcheck:
      test: ["CMD", "curl", "--fail", "http://localhost:8501/_stcore/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s

  # Service optionnel : Base de données PostgreSQL
  # Décommentez si vous avez besoin d'une DB
  # postgres:
  #   image: postgres:15-alpine
  #   container_name: analytics_db
  #   environment:
  #     - POSTGRES_USER=analytics_user
  #     - POSTGRES_PASSWORD=secure_password_here
  #     - POSTGRES_DB=analytics_db
  #   volumes:
  #     - postgres_data:/var/lib/postgresql/data
  #   ports:
  #     - "5432:5432"
  #   restart: unless-stopped

  # Service optionnel : Redis pour le cache
  # Décommentez si vous utilisez Redis
  # redis:
  #   image: redis:7-alpine
  #   container_name: analytics_cache
  #   command: redis-server --appendonly yes
  #   volumes:
  #     - redis_data:/data
  #   ports:
  #     - "6379:6379"
  #   restart: unless-stopped

# Volumes pour persister les données
volumes:
  # postgres_data:
  # redis_data:
  data:
```

### 11.4 Créer le .dockerignore

Créez un fichier `.dockerignore` pour exclure les fichiers inutiles du build :

```bash
# Environnements virtuels
.venv/
venv/
env/

# Python cache
__pycache__/
*.py[cod]
*$py.class
*.so

# IDE
.vscode/
.idea/
*.swp
*.swo

# Git
.git/
.gitignore

# Documentation
README.md
MANUEL*.md
CLAUDE.md
docs/

# Tests
tests/
.pytest_cache/

# Fichiers de config locaux
.env.local
# Logs
*.log

# OS
.DS_Store
Thumbs.db

# Données locales (à adapter selon vos besoins)
# Décommentez si vous ne voulez pas inclure les données dans l'image
# data/

# Docker lui-même
Dockerfile
docker-compose.yml
.dockerignore
```

### 11.5 Construire et lancer l’application

**Construire l’image Docker**

```bash
docker compose build
```

Cette commande lit le Dockerfile et crée une image contenant votre application et toutes ses dépendances. Le build peut prendre 1-2 minutes la première fois.

**Lancer l’application**

```bash
docker compose up
```

Cette commande : 1. Crée les containers définis dans docker-compose.yml 2. Lance Streamlit sur le port 8501 3. Affiche les logs en temps réel

Pour lancer en arrière-plan (mode detached) :

```bash
docker compose up -d
```

**Accéder à l’application**

Ouvrez votre navigateur sur `http://localhost:8501`

**Voir les logs**

```bash
docker compose logs streamlit

# Suivre les logs en temps réel
docker compose logs -f streamlit
```

**Arrêter l’application**

```bash
docker compose down
```

Pour arrêter ET supprimer les volumes ( supprime les données) :

```bash
docker compose down -v
```

**Redémarrer après modification du code**

Si vous modifiez le code Python, vous devez reconstruire l’image :

```bash
docker compose down
docker compose build
docker compose up
```

Raccourci pour tout faire :

```bash
docker compose up --build
```

### 11.6 Variables d’environnement et secrets

Pour gérer les configurations sensibles (clés API, mots de passe DB), utilisez un fichier `.env`.

Créez `.env` à la racine :

```toml
# Database
POSTGRES_USER=analytics_user
POSTGRES_PASSWORD=votre_mot_de_passe_securise
POSTGRES_DB=analytics_db
POSTGRES_HOST=postgres
POSTGRES_PORT=5432

# API Keys
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...

# App Config
APP_ENV=production
DEBUG=false
```

**Important** : Ajoutez `.env` à votre `.gitignore` pour ne JAMAIS le committer.

Modifiez `docker-compose.yml` pour utiliser ce fichier :

```yaml
services:
  streamlit:
    env_file:
      - .env
    environment:
      - DATABASE_URL=postgresql://${POSTGRES_USER}:${POSTGRES_PASSWORD}@postgres:5432/${POSTGRES_DB}
```

Dans votre code Python, lisez les variables :

```python
import os
from dotenv import load_dotenv

load_dotenv()  # Charge .env en développement

OPENAI_KEY = os.getenv("OPENAI_API_KEY")
DB_URL = os.getenv("DATABASE_URL")
```

### 11.7 Configuration multi-environnement

Créez différents fichiers docker-compose pour dev et prod.

**docker-compose.dev.yml** (développement)

```yaml
version: '3.8'

services:
  streamlit:
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "8501:8501"
    volumes:
      # En dev, monter le code source pour hot reload
      - .:/app
    environment:
      - STREAMLIT_SERVER_RUN_ON_SAVE=true
      - APP_ENV=development
      - DEBUG=true
    command: streamlit run main.py --server.runOnSave=true
```

**docker-compose.prod.yml** (production)

```yaml
version: '3.8'

services:
  streamlit:
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "8501:8501"
    environment:
      - APP_ENV=production
      - DEBUG=false
      - STREAMLIT_SERVER_RUN_ON_SAVE=false
    restart: always
    deploy:
      replicas: 2  # Lancer 2 instances
      resources:
        limits:
          cpus: '2.0'
          memory: 2G
```

Lancer en dev :

```bash
docker compose -f docker-compose.dev.yml up
```

Lancer en prod :

```bash
docker compose -f docker-compose.prod.yml up -d
```

### 11.8 Déployer sur un serveur

Une fois votre configuration Docker prête, le déploiement sur un serveur (VPS, AWS EC2, etc.) est simple. **Étape 1 : Préparer le serveur**

Connectez-vous en SSH et installez Docker :

```bash
ssh user@votre-serveur.com

# Installer Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Installer Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" \
    -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

**Étape 2 : Transférer le code**

Option A : Via git (recommandé)

```bash
# Sur le serveur
git clone https://github.com/votre-compte/votre-projet.git
cd votre-projet
```

Option B : Via SCP

```bash
# Depuis votre machine locale
scp -r . user@votre-serveur.com:/home/user/app/
```

**Étape 3 : Configurer les variables d’environnement**

```bash
# Sur le serveur
nano .env
# Remplir les valeurs de production
```

**Étape 4 : Lancer l’application**

```bash
docker compose -f docker-compose.prod.yml up -d
```

**Étape 5 : Configurer le reverse proxy (optionnel mais recommandé)**

Pour accéder à votre app via un nom de domaine (exemple.com au lieu de exemple.com:8501), utilisez Nginx comme reverse proxy.

Installer Nginx :

```bash
sudo apt update
sudo apt install nginx
```

Créer la configuration Nginx :

```bash
sudo nano /etc/nginx/sites-available/streamlit
```

Contenu :

```nginx
server {
    listen 80;
    server_name votre-domaine.com;

    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        # WebSocket support
        proxy_read_timeout 86400;
    }
}
```

Activer la configuration :

```bash
sudo ln -s /etc/nginx/sites-available/streamlit /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

**Étape 6 : HTTPS avec Let’s Encrypt (recommandé)**

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d votre-domaine.com
```

Certbot va automatiquement configurer HTTPS et renouveler le certificat.

### 11.9 Maintenance et monitoring

**Voir les logs**

```bash
docker compose logs -f streamlit
```

**Redémarrer l’application**

```bash
docker compose restart streamlit
```

**Mettre à jour l’application**

```bash
git pull                                     # Récupérer les dernières modifications
docker compose -f docker-compose.prod.yml build  # Reconstruire l'image
docker compose -f docker-compose.prod.yml up -d  # Relancer
```

**Monitoring avec Docker stats**

```bash
docker stats analytics_ventes_pro
```

Affiche l’utilisation CPU, mémoire, réseau en temps réel.

**Backup des données**

Si vous utilisez des volumes Docker :

```bash
# Backup
docker run --rm -v analytics_data:/data -v $(pwd):/backup \
    alpine tar czf /backup/data-backup.tar.gz -C /data .

# Restore
docker run --rm -v analytics_data:/data -v $(pwd):/backup \
    alpine tar xzf /backup/data-backup.tar.gz -C /data
```

**Nettoyage**

Supprimer les images et containers inutilisés :

```bash
docker system prune -a
```

### 11.10 Troubleshooting Docker

**Le container ne démarre pas**

```bash
docker compose logs streamlit
```

Regardez le message d’erreur. Souvent :

- Dépendance manquante → Vérifiez pyproject.toml
- Port déjà utilisé → Changez le port dans docker-compose.yml
- Permission denied → Vérifiez les volumes montés

**L’app est lente**

Augmentez les ressources dans docker-compose.yml :

```yaml
deploy:
  resources:
    limits:
      cpus: '4.0'
      memory: 4G
```

**Les modifications ne sont pas prises en compte**

Reconstruisez l’image :

```bash
docker compose build --no-cache
docker compose up
```

**Erreur “port already allocated”**

Un autre processus utilise le port 8501. Changez le port : `ports:` `- "8502:8501" # Accessible sur localhost:8502`

## 12. Bonnes Pratiques

### 12.1 Organisation du code

**Respecter la séparation des responsabilités**

- **Pages** : Logique d’affichage uniquement, pas de calculs complexes

- **Components** : Éléments UI réutilisables, pas de logique métier

- **Utils** : Fonctions utilitaires et helpers, pas d’appels Streamlit

- **Models** (si vous en créez) : Logique métier et traitement de données

**Nommer clairement**

```python
# Bon
def calculate_monthly_revenue(df: pd.DataFrame) -> float:
    ...

# Moins bon
def calc(df):
    ...
```

**Éviter les fonctions trop longues**

Si une fonction fait plus de 50 lignes, décomposez-la.

### 12.2 Performance

**Utiliser le cache intelligemment**

```python
@st.cache_data(ttl=3600)  # Cache 1 heure
def load_data_from_api():
    return requests.get("...").json()

@st.cache_data
def process_data(df: pd.DataFrame) -> pd.DataFrame:
    # Calculs lourds
    return result
```

Utilisez `@st.cache_data` pour les données et `@st.cache_resource` pour les ressources (connexions DB, modèles ML).

**Éviter les recalculs inutiles**

```python
# Mauvais : recalcule à chaque interaction
total = df['sales'].sum()
st.metric("Total", total)

# Bon : met en cache
@st.cache_data
def get_total_sales(df):
    return df['sales'].sum()

st.metric("Total", get_total_sales(df))
```

**Lazy loading pour les graphiques**

Ne créez les graphiques que quand nécessaire :

```python
with st.expander("Voir le graphique détaillé"):
    # Ce code ne s'exécute que si l'utilisateur ouvre l'expander
    fig = create_complex_chart(df)
    st.plotly_chart(fig)
```

### 12.3 UX et accessibilité

**Feedback utilisateur**

Utilisez les widgets de feedback :

```python
with st.spinner("Chargement des données..."):
    data = load_data()

st.success("Données chargées avec succès!")
```

**Messages d’erreur clairs** `try:` `result = risky_operation()` `except ValueError as e:` `st.error(f"Erreur de validation : {e}")` `st.info("Vérifiez que vos données contiennent les colonnes requises.")` `except Exception as e:` `st.error(f"Erreur inattendue : {e}")` `st.exception(e) # Affiche la stack trace en mode debug`

**Help text et tooltips**

```python
st.metric(
    "Taux de conversion",
    "4.8%",
    help="Pourcentage de visiteurs qui effectuent un achat"
)
```

**Loading states**

Ne laissez jamais l’utilisateur devant une page blanche :

```python
placeholder = st.empty()

with placeholder.container():
    st.info("Chargement en cours...")
    data = load_big_dataset()

placeholder.empty()  # Efface le message
st.dataframe(data)
```

### 12.4 Sécurité

**Ne jamais committer de secrets**

Utilisez `st.secrets` ou des variables d’environnement :

```toml
# .streamlit/secrets.toml (jamais committer ce fichier)
[database]
host = "localhost"
user = "admin"
password = "secret123"

# Dans le code
import streamlit as st

db_config = st.secrets["database"]
conn = connect(host=db_config["host"], ...)
```

**Valider les entrées utilisateur**

```python
uploaded_file = st.file_uploader("CSV file")

if uploaded_file:
    # Vérifier le type
    if not uploaded_file.name.endswith('.csv'):
        st.error("Seuls les fichiers CSV sont acceptés")
        st.stop()

    # Vérifier la taille
    if uploaded_file.size > 10_000_000:  # 10 MB
        st.error("Fichier trop volumineux (max 10 MB)")
        st.stop()

    df = pd.read_csv(uploaded_file)
```

**Sanitiser les affichages**

Méfiez-vous des injections HTML/JS si vous affichez du contenu utilisateur :

```python
# Dangereux
user_input = st.text_input("Nom")
st.markdown(f"<h1>{user_input}</h1>", unsafe_allow_html=True)  #  XSS

# Sûr
st.markdown(f"<h1>{st.escape(user_input)}</h1>", unsafe_allow_html=True)
# Ou mieux : n'utilisez pas unsafe_allow_html avec des données utilisateur
st.title(user_input)
```

### 12.5 Tests

Créez des tests pour vos fonctions utilitaires et composants.

**Structure**

```
tests/
├── __init__.py
├── test_helpers.py
├── test_components.py
└── test_pages.py
```

**Exemple de test pour helpers**

```python
# tests/test_helpers.py
from analytics_ventes_pro.utils.helpers import format_number, safe_divide
import pytest

def test_format_number():
    assert format_number(1000) == "1 000"
    assert format_number(1234567) == "1 234 567"
    assert format_number(1000, prefix="€") == "€1 000"
    assert format_number(1000, suffix="K") == "1 000K"

def test_safe_divide():
    assert safe_divide(10, 2) == 5.0
    assert safe_divide(10, 0, default=0) == 0
    assert safe_divide(10, 0, default=None) is None

def test_safe_divide_with_nan():
    import pandas as pd
    assert safe_divide(10, pd.NA, default=0) == 0
```

Lancer les tests :

```bash
just test
# ou
uv run pytest tests/ -v
```

### 12.6 Versioning et Git

**Commits sémantiques**

Utilisez la convention Conventional Commits :

```
feat: add new KPI card component
fix: correct date filter bug
docs: update MANUEL with Docker section
chore: update dependencies
refactor: simplify chart creation logic
test: add tests for helpers
```

**Branching strategy**

```
main          # Production
develop       # Développement
feature/xxx   # Nouvelles fonctionnalités
fix/xxx       # Corrections de bugs
```

**Fichiers à committer**

Toujours committer :

- Code source (`*.py`)
- Configuration (`pyproject.toml`, `.streamlit/config.toml`)
- Lock files (`uv.lock`)
- Documentation (`README.md`, `MANUEL.md`)
- Docker (`Dockerfile`, `docker-compose.yml`)

Ne jamais committer :

- Environnements virtuels (`.venv/`)
- Cache Python (`__pycache__/`, `*.pyc`)
- Secrets (`.env`, `.streamlit/secrets.toml`)
- Données volumineuses (`data/*.csv` si > quelques KB)
- Fichiers IDE (`.vscode/`, `.idea/`)

### 12.7 Documentation

**README.md du projet**

Votre README généré inclut déjà l’essentiel, mais enrichissez-le avec :

- Screenshots de l’application
- Instructions de déploiement spécifiques
- Guides d’utilisation pour les utilisateurs finaux
- FAQ

**Docstrings dans le code**

Chaque fonction publique doit avoir une docstring :

```python
def calculate_conversion_rate(visits: int, conversions: int) -> float:
    """
    Calcule le taux de conversion.

    Args:
        visits: Nombre de visites
        conversions: Nombre de conversions

    Returns:
        Taux de conversion entre 0 et 1

    Raises:
        ValueError: Si visits ou conversions est négatif

    Example:
        >>> calculate_conversion_rate(1000, 50)
        0.05
    """
    if visits < 0 or conversions < 0:
        raise ValueError("Les valeurs doivent être positives")

    return safe_divide(conversions, visits, default=0.0)
```

**Changelog**

Maintenez un fichier `CHANGELOG.md` pour tracer les changements :

```markdown
# Changelog

## [1.2.0] - 2024-03-15

### Added
- Nouveau composant KPI Card avec sparklines
- Support Docker Compose pour déploiement

### Changed
- Amélioration des performances des graphiques

### Fixed
- Correction du filtre de dates sur mobile

## [1.1.0] - 2024-02-01

...
```

### 12.8 Monitoring et logging

**Logging structuré**

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

def main():
    logger.info("Application démarrée")

    try:
        data = load_data()
        logger.info(f"Données chargées : {len(data)} lignes")
    except Exception as e:
        logger.error(f"Erreur chargement données : {e}", exc_info=True)
```

**Tracking des métriques utilisateur**

Utilisez les helpers du template :

```python
from analytics_ventes_pro.utils.helpers import log_user_action

# Logger les actions importantes
log_user_action("export_data", details={'format': 'csv', 'rows': len(df)})
log_user_action("filter_applied", details={'filter': 'last_30_days'})
log_user_action("chart_viewed", details={'chart_type': 'line'})

# Analyser les logs
if st.sidebar.checkbox("Voir analytics"):
    actions = st.session_state.get('user_actions', [])
    st.json(actions)
```

### 12.9 Déploiement continu

**GitHub Actions pour CI/CD**

Créez `.github/workflows/deploy.yml` :

```yaml
name: Deploy to Production

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v3

    - name: Install uv
      run: pip install uv

    - name: Run tests
      run: |
        uv sync
        uv run pytest tests/

    - name: Run linting
      run: |
        uv run ruff check .
        uv run ruff format --check .

    - name: Build Docker image
      run: docker build -t myapp:latest .

    - name: Deploy to server
      env:
        SSH_KEY: ${{ secrets.SSH_PRIVATE_KEY }}
      run: |
        # Script de déploiement SSH
        ssh user@server 'cd /app && docker compose pull && docker compose up -d'
```

## Conclusion

Vous avez maintenant en main un template professionnel et un guide complet pour créer, développer et déployer des applications Streamlit de qualité production.

### Récapitulatif des concepts clés

1. **Template vs Application** : StreamlitTurbo est un générateur de projets, pas une application à cloner
2. **uv** : Gestionnaire de dépendances moderne et rapide, remplaçant pip
3. **just** : Command runner pour automatiser toutes les tâches de développement
4. **Composants réutilisables** : Architecture modulaire pour productivité et maintenabilité
5. **Thèmes** : 4 thèmes professionnels personnalisables
6. **Docker** : Déploiement simplifié et portable

### Prochaines étapes

1. Générez votre premier projet avec `copier copy`
2. Explorez les composants inclus
3. Créez vos propres composants custom
4. Déployez avec Docker
5. Partagez avec la communauté !

### Ressources

- Documentation Streamlit officielle : https://docs.streamlit.io

- Galerie d’exemples : https://streamlit.io/gallery

- Forum communauté : https://discuss.streamlit.io

- uv documentation : https://github.com/astral-sh/uv

- just documentation : https://github.com/casey/just

### Support

Pour des questions ou du support sur le template StreamlitTurbo :

- GitHub Issues : https://github.com/gpenessot/StreamlitTurbo/issues
- Email : gael.penessot@gmail.com

### Contribuer

Le template est open-source. Les contributions sont bienvenues :

- Signaler des bugs
- Proposer des améliorations
- Ajouter de nouveaux composants
- Améliorer la documentation

**Bon développement avec StreamlitTurbo ! **
