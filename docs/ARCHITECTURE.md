# Architecture
**Choix : site statique HTML/CSS/JS sans framework**, compatible GitHub Pages. Justification : 12 pages, contenus peu changeants, aucun besoin d'état ni de serveur ; un framework n'apporterait aucun gain mesurable et compliquerait la maintenance.

- `data/` : contenus (site, projets, galerie) en français et en anglais (`*.en.json`). Un projet se modifie sans toucher au code.
- `build.py` : génère les pages (FR à la racine, EN dans `/en/`), `sitemap.xml`, `robots.txt`, `404.html`.
- `build_preview.py` : génère l'aperçu en un seul fichier (images intégrées).
- `assets/css/style.css`, `assets/js/main.js` : styles et interactions (menu, filtres, visionneuse, apparition).
- `img/` : images en WebP (originaux conservés). `docs/legacy/` : ancienne version du site.
Branche de travail : `feature/portfolio-2027`. Aucun déploiement automatique.
- `assets/fonts/` : Syne et Manrope hébergées localement (aucune dépendance à Google Fonts). `img/t/` : miniatures générées par `build.py`.
