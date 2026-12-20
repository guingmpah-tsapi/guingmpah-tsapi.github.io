# Design system
Source : assets/css/style.css (variables en haut du fichier).

**Couleurs** : fond anthracite #17191d, surface #1f2227, filets #32363d, texte ivoire #f5f5f0, texte secondaire #b9bbb4, vert #2cee3c et orange #ff7a00 (repris du logo AJ), texte sur accent #0d0f12. Le vert et l'orange servent aux accents, jamais aux grands aplats (sauf la section Contact, fond ivoire).
**Typographie** : Syne (titres), Manrope (texte). Échelle : 0,8125 / 0,9375 / 1,0625 / 1,375 rem, puis titres fluides (clamp).
**Espacements** : 0,5 / 1 / 1,5 / 2,5 / 4 / 6,5 rem. **Grille** : conteneur 1280 px, marges fluides, grilles 2 et 4 colonnes qui passent à 1 colonne sous 900 px.
**Composants** : boutons (plein vert, contour), pastille de disponibilité, cartes de projet, filtres, galerie en colonnes, visionneuse (dialog natif), fiche de projet (métadonnées, planches, palette), navigation projet précédent/suivant, menu mobile, sélecteur FR/EN.
**États** : focus visible vert sur tous les éléments interactifs, survol, bouton actif des filtres (aria-pressed). **Mouvement** : apparition douce, désactivée avec prefers-reduced-motion. Pas d'écran de chargement, pas de curseur personnalisé.
