# Guide de contenu
**Ajouter un visuel à la galerie** : placer l'image WebP dans `img/`, ajouter une entrée dans `data/gallery.json` (id, src, title, cat, w, h, alt, tag facultatif), sa traduction dans `data/gallery.en.json`, puis `python3 build.py`.
**Ajouter une étude de cas** : ajouter un bloc dans `data/projects.json` et `data/projects.en.json` (même slug, mêmes sections), puis `python3 build.py`.
**Règles** : ne rien inventer (client, année, résultat, témoignage, compétence) ; indiquer le statut d'un travail (projet personnel, concept, stage) ; masquer les données personnelles de tiers ; texte alternatif descriptif ; nouveau numéro de contact 675 73 39 73 uniquement.
**Après chaque modification** : `python3 build.py`, tester, puis déposer les fichiers générés.
