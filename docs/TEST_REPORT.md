# Rapport de tests, version 1 (19/12/2026)

## Exécuté (Chromium via Playwright, site servi en local)
- Pages : accueil, Malewa Beauty, Wira Consulting, 404.
- Largeurs : 360, 390, 768, 1024, 1440, 1920 px : aucun débordement horizontal, aucune image cassée, aucune erreur console, aucune réponse HTTP 4xx/5xx.
- Menu mobile : s'ouvre et se referme (aria-expanded).
- Filtres de galerie : 22 visuels -> 5 pour « Logos et identités », annonce vocale du nombre de résultats.
- Lightbox : ouverture, flèches gauche/droite, Échap, retour du focus sur la miniature.
- prefers-reduced-motion : contenu visible, transitions coupées.
- Captures d'écran 390 px et 1440 px relues visuellement.

## Non exécuté
- Lighthouse (performance, accessibilité, SEO) : à lancer après mise en ligne.
- Test avec lecteur d'écran, mesure de contraste, réseau lent réel.
- Rendu avec les polices Syne et Manrope : le bac à sable est hors ligne, les captures utilisent la police de secours. À vérifier après mise en ligne.
- Liens externes (LinkedIn, Facebook, WhatsApp) non ouverts.
- Version anglaise : non construite.

## Mise à jour, version bilingue (19/12/2026)
Exécuté : 12 pages (6 FR + 6 EN) sur 360, 390, 768, 1440 et 1920 px : aucun débordement, aucune image cassée, aucune erreur console, aucune réponse 4xx.
Bouton FR/EN : accueil et études de cas, vers la page équivalente. Filtre et visionneuse de la galerie en anglais : OK. Aperçu en un seul fichier (FR + EN) testé de la même façon.
Non exécuté : Lighthouse, lecteur d'écran, hreflang validé par un outil externe, polices Syne/Manrope.

## Lot 4 : mesures (19/12/2026)
**Lighthouse (simulation mobile, serveur local)** : accueil FR et EN : performance 99, accessibilité 100, bonnes pratiques 96, SEO 100 ; LCP 1,8 à 1,9 s ; CLS 0 ; TBT 0 ms. Étude de cas Malewa (avant optimisation du hero) : 100 / 100 / 96 / 100, LCP 1,4 s.
Les « bonnes pratiques » à 96 viennent d'une erreur console : les polices Google n'étaient pas joignables depuis l'environnement de test. À remesurer en ligne.
**axe-core (WCAG 2.2 AA + bonnes pratiques)** : 0 violation sur 12 pages, en mobile et en bureau. Un contrôle automatique ne remplace pas un test avec lecteur d'écran.
**Ce sont des mesures de laboratoire**, pas des données d'utilisateurs réels (INP non mesuré).
Optimisation faite : images du hero allégées (204 Ko vers 68 Ko), priorité de chargement sur l'image principale.

## Évaluation interne (grille du cahier des charges), à distinguer des mesures
Direction artistique 11/15 · Présentation des réalisations 12/15 · Études de cas 8/15 · Positionnement 8/10 · Expérience utilisateur 8/10 · Adaptation aux recruteurs 4/10 · Performance 8/8 · Responsive 5/5 · Accessibilité 4/5 · Référencement 3/4 · Maintenabilité 3/3 = **74/100**.
L'objectif de 90 n'est pas atteint. Raisons : pas de CV ni de photo, études de cas sans intention créative ni processus (informations à fournir par Adrien), polices non vérifiées en ligne.

## Mise à jour du 20/12/2026
Après ajout de 7 visuels et refonte de 2 études de cas : 12 pages sur 360 à 1920 px sans débordement, image cassée ni erreur ; axe-core : 0 violation (mobile et bureau) ; galerie de 39 visuels en FR et EN ; aperçu en un fichier testé. Lighthouse non relancé après cet ajout.
