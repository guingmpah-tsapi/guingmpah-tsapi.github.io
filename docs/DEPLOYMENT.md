# Mise en ligne sur GitHub Pages
1. Décompresser l'archive. Elle contient le site complet (index.html, projets/, img/, assets/, data/, docs/).
2. Dans ton dépôt `guingmpah-tsapi.github.io`, crée une branche `feature/portfolio-2027` et dépose-y les fichiers (tu peux garder `img/` existant : les anciennes images sont conservées).
3. Vérifie l'aperçu, puis fusionne dans `main`. L'ancienne page est sauvegardée dans `docs/legacy/`.
4. Ajouter un projet : modifier `data/projects.json` ou `data/gallery.json`, lancer `python3 build.py`, déposer les fichiers générés.
5. Le site est bilingue : déposer aussi le dossier `en/`. Après mise en ligne, vérifier https://guingmpah-tsapi.github.io/en/ et le bouton FR/EN.
6. Mise à jour du 20/12 : déposer les 12 pages HTML (index.html, 404.html, en/, projets/), le dossier assets/ (css, js, fonts) et le dossier img/t/. Supprimer img/22.webp (SmartEvents) du dépôt.
