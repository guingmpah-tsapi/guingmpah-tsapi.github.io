# AUDIT — Portfolio Adrien Julien (état au 19/12/2026)

Dépôt : `guingmpah-tsapi/guingmpah-tsapi.github.io` (branche `main`, 2 commits du 29/11/2026, « Add files via upload »).
Méthode : dépôt cloné et lu en local, 29 images examinées visuellement (planches contact), code HTML/CSS/JS lu.
**Non réalisé à ce stade** : audit Lighthouse, test sur navigateur réel, test de contraste mesuré, ouverture des liens LinkedIn/Facebook. Les points marqués « à vérifier » restent à confirmer.

---

## 1. Structure technique

| Élément | Constat |
|---|---|
| Arborescence | `index.html` (85 Ko) + `img/` (29 fichiers `.webp`, 2,4 Mo au total). Aucun CSS ni JS séparé. |
| Architecture | Page unique. CSS et JS sont incorporés dans le HTML. Les données des 29 réalisations sont en dur dans le script. |
| Logos | Les logos (chargement, hero, navigation, contact, pied de page) sont **incorporés en base64** dans le HTML, certains en double. Cela alourdit la page et complique la maintenance. |
| Images | Déjà en WebP, 83 Ko en moyenne, dimensions renseignées, chargement différé dans les grilles. **Point fort.** |
| Pages individuelles | Aucune. Les catégories fonctionnent par ancre (`#flyers`, `#logos`…). Pas d'URL partageable par projet, pas de page indexable par catégorie. |
| Fichiers manquants | `404.html`, `favicon`, `sitemap.xml`, `robots.txt`, CV, README. |
| Git | Aucune branche de travail. À créer avant la refonte (`feature/portfolio-2027`). |

## 2. Contenu et positionnement

- La page d'accueil montre le logo, une phrase et deux boutons. **Aucune réalisation visible au premier écran.**
- Rubriques absentes : CV, expérience détaillée, processus créatif, études de cas, version anglaise.
- Le contenu « À propos » est honnête et bien dosé (graphiste depuis peu, stage SSH). À conserver dans l'esprit.
- 19 des 29 réalisations sont dans « Flyers » : un seul bac mélange travaux clients, exercices personnels et défi des 30 jours.
- Liens de contact : WhatsApp (675 73 39 73) et e-mail sont corrects. **Facebook est affiché en texte sans lien. LinkedIn est absent.**

## 3. Expérience utilisateur et animations

| Point | Constat | Risque |
|---|---|---|
| Écran de chargement | Logo + barre, levé après ~1,5 s après le chargement, avec garde-fous à 3,8 s et 4,5 s. | Délai artificiel qui retarde l'accès au contenu. |
| Curseur personnalisé | `cursor:none` sur appareils avec souris. | Gêne la navigation, parfois imprécis. |
| Rideau de transition | Environ 1,9 s à chaque changement de catégorie. | Ralentit la consultation. |
| Inclinaison 3D du hero et des cartes | Effet au survol. | Décoratif. |
| `prefers-reduced-motion` | Présent. **Point fort.** | À vérifier : couvre-t-il le curseur et le rideau ? |

Ces trois premiers points sont à alléger, car ton propre cahier des charges interdit un chargement artificiellement long et un curseur gênant.

## 4. Accessibilité (lecture du code)

- Points forts : `lang="fr"`, `:focus-visible`, `aria-label` sur les cartes, lightbox avec `role="dialog"`, touches Échap et flèches.
- À corriger ou à vérifier : textes alternatifs courts (titre seul) sans description du visuel ; vignettes de catégories avec `alt=""` ; piège de focus dans la lightbox et le menu ; contraste non mesuré ; image du hero identique au logo du chargement.

## 5. SEO

Présents : `<title>` et `<meta description>`.
Absents : URL canonique, Open Graph, aperçu de partage, favicon, `sitemap.xml`, `robots.txt`, données structurées, `hreflang`, liens vers LinkedIn/Facebook.
Conséquence : peu de visibilité sur « graphiste Yaoundé » et un aperçu pauvre lors d'un partage WhatsApp.

## 6. Palette et typographie actuelles

Fond `#1c1d20`, vert `#2cee3c`, orange `#ff7a00`, polices Syne et Manrope.
Le vert et l'orange reprennent ceux de ton logo AJ (point vert, triangle orange). **Recommandation** : garder ces couleurs dans un premier temps, car elles sont cohérentes avec ta marque, et tester la palette du prompt (`#C8F75A`, `#FF7638`, `#17191D`) en comparaison avant de trancher. Syne et Manrope sont déjà en place : à conserver.

---

## 7. Inventaire des 29 réalisations

Légende : **A** = projet majeur, **B** = galerie, **C** = à retravailler ou à vérifier avant publication.

| N° | Titre actuel | Catégorie | Classe | Observation |
|---|---|---|---|---|
| 01 | Bon début de semaine, mes followers | Flyers | C | Ancien numéro (699 51 13 42) visible. |
| 02 | Bon début de semaine, AJ Graphic Designer | Flyers | C | Ancien numéro visible. |
| 03 | SmartCamp, élève | Flyers | A | Série SmartCamp. Forte typographie. |
| 04 | SmartCamp, plus qu'un cours | Flyers | A | Série SmartCamp. Bonne hiérarchie. |
| 05 | SmartCamp, la clé de la réussite | Flyers | A | Série SmartCamp. Maquette de l'application. |
| 06 | Amphimill, débloque ton avenir | Flyers | A | Série Amphimill. Visuel d'application. |
| 07 | Amphimill, Coco vous envoie | Flyers | C | Personnage 3D : à confirmer (création de toi ? source ?). |
| 08 | SSH, solutions digitales | Flyers | A | Visuel institutionnel solide. |
| 09 | Stand Sanor Joy's, Yafé 2026-2027 | Flyers | B | Travail client. Numéros du client visibles (publics sur l'affiche). |
| 10 | Challenge 30 jours / 30 visuels | Flyers | C | Personnage de caricature : source à confirmer. |
| 11 | Je suis designer | Flyers | C | Personnage de film d'animation : droits à confirmer. |
| 12 | Fête des enseignants | Flyers | C | Ancien numéro visible. |
| 13 | Journée des services gratuits | Flyers | C | Personnages 3D : source à confirmer. |
| 14 | Une bonne idée mérite un design | Flyers | C | Ancien numéro visible. |
| 15 | Mes services | Flyers | B | Utile pour la section Expertises. |
| 16 | Coca-Cola, Taste the feeling | Flyers | C | Marque tierce : à présenter comme **concept personnel**, jamais comme collaboration. |
| 17 | Bon mois d'octobre | Flyers | C | Ancien numéro visible. |
| 18 | SmartCamp, Polytech Éséka | Flyers | A | Campagne événementielle SmartCamp. |
| 19 | Blackcraft, plomberie | Flyers + Logos | A | Client réel, bon cas pratique. |
| 20 | Identité Graphic Designer | Logos | A | Ta propre identité AJ. |
| 21 | JNB Marcos Hospitality | Logos | A | Logo propre, 3 déclinaisons. |
| 22 | SmartEvents | Logos | A | **La meilleure pièce** : planche de marque complète (concept, déclinaisons, palette, typographie, mises en situation). |
| 23 | SmartBook | Logos | B | Logo seul. À compléter avec un contexte pour passer en A. |
| 24 | Invitation de mariage | Événements | B | Noms de particuliers visibles (accord client déclaré). |
| 25 | Affiche de soutenance de master | Événements | C | Données de tiers : nom, jury, thème. Masquage à envisager. |
| 26 | Programme d'obsèques | Événements | B | Dossier sensible, publication déjà évoquée avec ta famille. |
| 27 | Badge stagiaire SSH | Badges et CV | C | Ancien numéro visible. Document personnel. |
| 28 | CV professionnel, hôtellerie | Badges et CV | C | **Données personnelles d'une tierce personne** (photo, téléphone, ville). À masquer ou à retirer. |
| 29 | Panneau SSH Digital Solutions | Signalétique | B | Bonne pièce de signalétique. |

**Bilan** : 10 en A, 7 en B, 12 en C.

## 8. Points critiques à traiter

1. **Ancien numéro (699 51 13 42)** sur 01, 02, 12, 14, 17 et 27. Il ne doit plus être utilisé : ces visuels sont à mettre à jour avec le 675 73 39 73 ou à masquer.
2. **Données de tiers** sur 25 et 28 (et noms de particuliers sur 24) : masquage ou accord écrit.
3. **Personnages et marques** sur 07, 10, 11, 13 et 16 : je n'ai pas de preuve sur leur origine. Ces visuels risquent d'être lus comme du contenu généré ou protégé. Un recruteur qui demande « pas d'IA » ou une vérification des droits peut s'en inquiéter. Merci de me dire pour chacun s'il est entièrement de ta main, et si tu as les fichiers sources.
4. **Mélange des statuts** : projets clients, projets SSH, exercices, concepts et défi personnel sont tous présentés pareil. Chaque pièce doit porter un statut (client, entreprise, personnel, concept).

## 9. Études de cas proposées (à valider)

| Étude de cas | Pièces | Force |
|---|---|---|
| SmartEvents | 22 | Système de marque complet |
| SmartCamp | 03, 04, 05, 18 | Série de campagnes, plusieurs formats |
| Amphimill | 06 (+ 07 après vérification) | Campagne d'application |
| Blackcraft | 19 | Client réel, logo + visuel |
| JNB Marcos Hospitality | 21 | Identité logo |
| Identité AJ | 20 | Ta marque personnelle |

## 10. Informations manquantes (extrait)

- CV en PDF (aucun CV à toi n'est dans le portfolio).
- Photo professionnelle autorisée pour la section À propos.
- Rôle exact, année, outils et livrables pour chaque étude de cas.
- Origine des personnages 07, 10, 11, 13.
- Anglais : niveau réel (ne pas afficher « bilingue » sans preuve).
- Croquis, moodboards, fichiers sources pour montrer le processus.

## 11. À conserver absolument

Images en WebP optimisées, logos AJ et ses trois déclinaisons, ton ton de présentation sincère, le respect du clavier (focus), `prefers-reduced-motion`, la compatibilité GitHub Pages.
