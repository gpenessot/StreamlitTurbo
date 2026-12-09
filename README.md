<p align="center">
  <a href="https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=streamlitturbo">
    <img src="assets/hero.svg" alt="StreamlitTurbo par @gpenessot : arrête de recommencer tes projets Streamlit de zéro." width="100%" />
  </a>
</p>

<p align="center">
  <a href="#demarrage"><img src="assets/cta-demarrer.svg" alt="Générer mon projet" height="30" /></a>
  <a href="https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=streamlitturbo"><img src="assets/cta-hard-mode.svg" alt="Hard Mode 1:1" height="30" /></a>
  <a href="https://www.mes-formations-data.fr/pack-integral?utm_source=github&utm_medium=readme&utm_campaign=streamlitturbo"><img src="assets/cta-pack-integral.svg" alt="Pack Intégral · 347 €" height="30" /></a>
  <a href="https://pim.ms/t8Oupvs"><img src="assets/cta-datagyver.svg" alt="DataGyver · 1 500+" height="30" /></a>
  <a href="https://linkedin.com/in/gael-penessot"><img src="assets/cta-linkedin.svg" alt="LinkedIn · 30k+" height="30" /></a>
</p>

<p align="center">
  <a href="https://streamlit.io"><img src="https://img.shields.io/badge/Streamlit-1.50+-FF4B4B?style=flat&labelColor=141417&logo=streamlit&logoColor=FF4B4B" alt="Streamlit 1.50+" /></a>
  <a href="https://python.org"><img src="https://img.shields.io/badge/Python-3.11+-FFD43B?style=flat&labelColor=141417&logo=python&logoColor=FFD43B" alt="Python 3.11+" /></a>
  <a href="https://github.com/astral-sh/uv"><img src="https://img.shields.io/badge/uv-powered-DE5FE9?style=flat&labelColor=141417&logo=uv&logoColor=DE5FE9" alt="uv" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Licence-MIT-10B981?style=flat&labelColor=141417" alt="Licence MIT" /></a>
</p>

<p align="center">
  <img src="docs/demo.gif" alt="Génération d'un projet StreamlitTurbo en une commande" width="100%" />
</p>

<p align="center"><img src="assets/heading-probleme.svg" alt="Tu te reconnais ?" width="100%" /></p>

Tu as une idée d'app. Tu ouvres un terminal. Et là :

- **Tu repars d'un `app.py` vide.** Encore. Comme les six fois d'avant. Et tu vas
  recopier la moitié du dernier projet en priant pour ne rien oublier.
- **Ton app devient un plat de spaghettis à la 3e page.** Tout dans un fichier,
  les graphiques dupliqués, un `if page ==` de 200 lignes.
- **Tu ne sais pas ce qu'est « bien faire ».** `src/` ou pas ? Où mettre les
  composants ? `requirements.txt` ou `pyproject.toml` ? Personne ne te l'a montré.
- **Ton app a l'air d'un prototype.** Le thème par défaut, la sidebar grise, les
  emojis en guise d'icônes. Fonctionnel, mais impossible à montrer à un client.
- **Le déploiement te surprend à chaque fois.** Quel fichier Streamlit Cloud
  lit-il vraiment : `uv.lock`, `requirements.txt`, `pyproject.toml` ? Il est 23h.

**Le coût réel : environ 4 heures perdues avant d'écrire ta première ligne
utile.** À chaque projet.

<p align="center"><img src="assets/heading-contenu.svg" alt="Ce que tu obtiens instantanément." width="100%" /></p>

Une seule commande, et tu démarres à l'étape 12 au lieu de l'étape 1.

### Une architecture que tu n'as pas à inventer

Le layout `src/` que la communauté Python utilise, appliqué à Streamlit : pages,
composants et utilitaires séparés. Ajouter une 8e page ne casse rien.
**Fini le fichier de 2000 lignes.**

### Une app qui a l'air finie, pas prototypée

Quatre thèmes prêts (Spotify dark, Eclair light, Corporate blue, Nature green),
polices **Poppins + Lato** embarquées, icônes **Material Design**, navigation en
haut de page. **Montrable à un client dès la première minute.**

### Huit composants graphiques réutilisables

`create_line_chart()`, `create_pie_chart()`, `create_gauge_chart()`… Tu appelles
une fonction, tu ne recopies plus 40 lignes de `update_layout()`. Et ils prennent
automatiquement la palette du thème choisi, **aucune couleur en dur à maintenir**.
**Plus 20 fonctions utilitaires** : formatage FR, calculs de croissance, export CSV,
cache.

### Un outillage 2026 déjà branché

**uv** pour des installations quasi instantanées, **just** pour les commandes,
**ruff** pour le format et le lint, **pytest** avec des tests d'exemple.
`just check` passe au vert dès la génération. **Zéro configuration à écrire.**

### Un déploiement sans surprise

Streamlit Community Cloud lit directement le `uv.lock` du projet : rien à
générer, versions exactement celles de ton poste. Un `requirements.txt` est aussi
livré pour les plateformes sans uv (`just requirements` le régénère).
**Tu pousses, ça marche.**

### Un template qui vieillit avec toi

Basé sur **Copier** : `uvx copier update` récupère les améliorations du template dans
tes projets déjà démarrés. **Pas un copier-coller mort.**

<p align="center"><img src="assets/heading-apercu.svg" alt="Un aperçu." width="100%" /></p>

**Dashboard** : filtres par date et catégorie, KPI, 5 graphiques Plotly, export CSV.
Chaque graphique est un appel de fonction, pas 40 lignes de `update_layout()`.

![Dashboard](docs/screenshots/dashboard.png)

| Accueil | Paramètres |
|---|---|
| ![Accueil](docs/screenshots/home.png) | ![Paramètres](docs/screenshots/settings.png) |
| Navigation en haut, KPI, présentation | Onglets, préférences en session |

_Thème Spotify dark, polices Poppins + Lato, icônes Material, graphiques accordés à
la palette du thème. Sortie de génération, sans une ligne de CSS._

<a id="demarrage"></a>
<p align="center"><img src="assets/heading-demarrage.svg" alt="Démarrage en 3 minutes." width="100%" /></p>

### Prérequis

Seul [uv](https://docs.astral.sh/uv/) est nécessaire :

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

`just` est optionnel mais recommandé : [comment l'installer](#faq).

### Générer ton projet

```bash
uvx copier copy gh:gpenessot/StreamlitTurbo mon-app
cd mon-app
```

`uvx` lance Copier sans rien installer.
Copier te pose six questions (nom, description, auteur, version de Python,
thème) et écrit le projet complet.

### Lancer

```bash
just setup   # crée le venv, installe tout (prod + dev)
just run     # ouvre l'app dans le navigateur
```

**Sans `just` :**

```bash
uv sync && uv run streamlit run main.py

# ou, sans uv :
pip install -r requirements.txt && streamlit run main.py
```

<p align="center"><img src="assets/heading-boite.svg" alt="Dans la boîte." width="100%" /></p>

```
mon-app/
├── main.py                    # Point d'entrée : navigation top
├── pyproject.toml             # Dépendances (source de vérité)
├── uv.lock                    # Lock lu par Streamlit Cloud
├── requirements.txt           # Fallback pour les plateformes sans uv
├── justfile                   # Toutes les commandes du projet
├── .streamlit/config.toml     # Thème, polices, couleurs de graphiques
├── src/mon_app/
│   ├── pages/                 # 1_home · 2_dashboard · 3_settings
│   ├── components/            # charts · footer · sidebar
│   └── utils/                 # 20 fonctions utilitaires
├── data/sample_data.csv       # Données d'exemple
└── tests/                     # Tests pytest
```

### Les commandes

| Commande | Effet |
|---|---|
| `just run` | Lance l'application |
| `just dev` | Lance avec rechargement auto |
| `just check` | Formate **et** vérifie le code (ruff) |
| `just test` | Lance les tests (pytest) |
| `just add pandas` | Ajoute une dépendance |
| `just requirements` | Régénère `requirements.txt` (plateformes sans uv) |
| `just help` | Affiche toutes les commandes |

<p align="center">
  <a href="https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=streamlitturbo">
    <img src="assets/callout-hard-mode.svg" alt="Hard Mode : l'anti-bootcamp data pour apprendre Git en équipe, les bonnes pratiques de software engineering et le dev agentique" width="100%" />
  </a>
</p>

<p align="center"><img src="assets/heading-deploiement.svg" alt="Déployer sans surprise." width="100%" /></p>

**Streamlit Community Cloud**, en deux commandes :

```bash
git add . && git commit -m "Ready for deployment"
git push
```

Puis sur [share.streamlit.io](https://share.streamlit.io) : connecte le repo,
sélectionne `main.py`, **Deploy**.

Streamlit Cloud cherche les fichiers de dépendances dans cet ordre et **n'en
utilise qu'un seul** : `uv.lock` → `Pipfile` → `environment.yml` →
`requirements.txt` → `pyproject.toml`. Le `uv.lock` du projet étant versionné,
c'est lui qui est utilisé, et ton `just add` suffit à le tenir à jour.

> **La règle à retenir :** modifie toujours `pyproject.toml` (via `just add`),
> jamais `requirements.txt` à la main. Ce dernier ne sert qu'aux plateformes sans
> uv (Railway, Render, Heroku…) : régénère-le avec `just requirements` avant de
> déployer là-bas.

Fonctionne aussi sur Railway, Render, Heroku, AWS / GCP / Azure.

<p align="center"><img src="assets/heading-plus-loin.svg" alt="Et si tu veux aller plus loin ?" width="100%" /></p>

Ce template couvre le démarrage d'un projet. Il s'arrête volontairement là où
commencent les vraies questions de production.

| | **StreamlitTurbo** (ce repo) | **Streamlit Unleashed** |
|---|:---:|:---:|
| Architecture modulaire | Oui | Enterprise, multi-modules |
| Thèmes & design | 4 thèmes | Design system complet |
| Composants graphiques | 8 | Bibliothèque étendue |
| Tests | Exemples | Suite complète + couverture |
| Authentification | — | Système complet |
| Base de données | — | Connecteurs + ORM |
| CI/CD | — | GitHub Actions prêtes |
| Déploiement | Manuel | 1-click |
| Monitoring & analytics | — | Intégrés |
| Performance & cache avancé | — | Patterns de scaling |

**Streamlit Unleashed est inclus dans le Pack Intégral** : les 4 formations pour
347 € au lieu de 692 €, en un paiement, accès à vie.

<p align="center">
  <a href="https://www.mes-formations-data.fr/formation/streamlit-unleashed?utm_source=github&utm_medium=readme&utm_campaign=streamlitturbo"><img src="assets/offer-unleashed.svg" alt="Streamlit Unleashed · 297 € · 7 modules, 44 leçons, cache, auth, Docker, CI/CD" width="49%" /></a>
  <a href="https://www.mes-formations-data.fr/pack-integral?utm_source=github&utm_medium=readme&utm_campaign=streamlitturbo"><img src="assets/offer-pack-integral.svg" alt="Pack Intégral · 347 € au lieu de 692 € · Streamlit Unleashed, Portfolio Impactant, SQL Mastery, ShipData" width="49%" /></a>
</p>

<a id="faq"></a>
<p align="center"><img src="assets/heading-faq.svg" alt="Questions fréquentes." width="100%" /></p>

<details>
<summary><b>Pourquoi Copier et pas un simple <code>git clone</code> ?</b></summary><br>

Un clone est mort à la seconde où tu le fais. Copier remplace les noms,
l'auteur, le thème et la version de Python **partout** dans le projet. Surtout,
`uvx copier update` te permet de récupérer plus tard les correctifs du template dans
un projet déjà bien avancé.
</details>

<details>
<summary><b>Je n'utilise ni <code>uv</code> ni <code>just</code>, c'est bloquant ?</b></summary><br>

Non. `pip install -r requirements.txt && streamlit run main.py` fonctionne, le
`requirements.txt` livré est complet. `uv` et `just` accélèrent le travail, ils ne
sont pas obligatoires.
</details>

<details>
<summary><b>Pourquoi la navigation est en haut et pas dans la sidebar ?</b></summary><br>

`st.navigation(position="top")` libère toute la largeur pour tes données, ce qui
compte sur un dashboard. Un composant `sidebar.py` est fourni si tu préfères :
appelle `render_sidebar()` et passe `initial_sidebar_state="expanded"` dans
`main.py`.
</details>

<details>
<summary><b>Je peux changer de thème après la génération ?</b></summary><br>

Oui. Tout est dans `.streamlit/config.toml` : couleurs, polices, rayons, palette
des graphiques. Édite, recharge. Pas besoin de régénérer le projet.
</details>

<details>
<summary><b>Quelles versions sont supportées ?</b></summary><br>

Python 3.11 à 3.14, Streamlit 1.50+. Le template utilise des fonctionnalités
récentes (navigation top, polices personnalisées, thème de sidebar) qui demandent
Streamlit 1.50 au minimum.
</details>

<details>
<summary><b>Comment installer <code>just</code> ?</b></summary><br>

```bash
# Windows
scoop install just        # ou : winget install --id Casey.Just

# macOS
brew install just

# Linux
sudo apt install just     # Debian/Ubuntu
sudo dnf install just     # Fedora
sudo pacman -S just       # Arch
```

[Toutes les options d'installation](https://github.com/casey/just#installation)
</details>

<p align="center">
  <a href="https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=streamlitturbo">
    <img src="assets/hard-mode.svg" alt="Hard Mode : l'anti-bootcamp data, les mains dans le cambouis (Git en équipe, software engineering, dev agentique pour la data)" width="100%" />
  </a>
</p>

<p align="center">
  <a href="https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=streamlitturbo"><img src="assets/footer-hard-mode.svg" alt="Hard Mode, anti-bootcamp 1:1" width="32%" /></a>
  <a href="https://pim.ms/t8Oupvs"><img src="assets/footer-datagyver.svg" alt="DataGyver, newsletter gratuite" width="32%" /></a>
  <a href="https://www.mes-formations-data.fr/pack-integral?utm_source=github&utm_medium=readme&utm_campaign=streamlitturbo"><img src="assets/footer-pack-integral.svg" alt="Pack Intégral, les 4 formations · 347 €" width="32%" /></a>
</p>

---

**Ressources** · [Documentation Streamlit](https://docs.streamlit.io) · [Galerie](https://streamlit.io/gallery) · [Forum](https://discuss.streamlit.io) · [uv](https://github.com/astral-sh/uv) · [just](https://github.com/casey/just) · [Copier](https://copier.readthedocs.io)

**Contact** · [gael.penessot@data-decision.io](mailto:gael.penessot@data-decision.io) · [LinkedIn](https://linkedin.com/in/gael-penessot) · [Issues](https://github.com/gpenessot/StreamlitTurbo/issues)

**Licence** · [MIT](LICENSE), libre d'utilisation et de modification.

*Créé par [Gaël Penessot](https://www.mes-formations-data.fr?utm_source=github&utm_medium=readme&utm_campaign=streamlitturbo) · Newsletter [DataGyver](https://pim.ms/t8Oupvs) · [Hard Mode 1:1](https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=streamlitturbo) · Ce template te fait gagner du temps ? Mets-lui une étoile.*
