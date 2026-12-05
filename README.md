# 語彙 Vocabulaire japonais

Appli web perso pour apprendre le vocabulaire japonais (JLPT N5 → N4, puis N3), en français.
Même moteur que les applis de grammaire et de kanji (voir [MOTEUR.md](MOTEUR.md)), mais l'accent est mis sur **le mot utilisé dans une phrase**, pas sur des flashcards.

- Leçon (≈ 15 mots d'un même thème, une phrase d'exemple par mot, pièges) → exercices → leçon suivante.
- Exercices : mot dans une phrase à trous, sens ↔ mot, lecture des kanji, mots proches, contraires, remise en ordre.
- Toutes les 5 leçons : un test du bloc (80 % pour continuer, 30 questions).
- Toutes les 10 leçons : un examen intermédiaire (40 questions) ; toutes les 20 : un grand examen (60).
- Tests et examens mélangent environ 25 % de rappels des leçons précédentes, et des questions de réflexion propres à chaque examen (`examTest`).
- Les erreurs reviennent en fin de série, puis en révision (répétition espacée).
- Progression synchronisée entre appareils via un Gist GitHub privé (optionnel).
- Fonctionne hors ligne une fois chargée ; installable sur l'écran d'accueil du téléphone.

Le plan complet des leçons est dans [PROGRAMME.md](PROGRAMME.md).

## Cohabitation avec l'appli de grammaire

Les deux applis sont sur le même domaine (`sapeuri2.github.io`) et ne doivent pas se marcher dessus :

| | Grammaire | Vocabulaire |
|---|---|---|
| Progression (localStorage) | `ng-state-v1` | `nv-state-v1` |
| Réglages de synchro | `ng-sync` | `nv-sync` |
| Fichier dans le Gist | `nihongo-grammaire-progression.json` | `nihongo-vocabulaire-progression.json` |
| Caches hors ligne | `cache:/nihongo-grammaire/:…` | `cache:/nihongo-vocabulaire/:…` (seuls ceux-là sont nettoyés) |

Les clés et le nom du Gist sont dans `js/config.js` : **ne jamais les changer** une fois l'appli en ligne.
La même clé GitHub (droit « gist ») peut servir aux deux applis : chacune crée son propre Gist.

## Moteur partagé

Le code (`js/`, `css/`, `sw.js`, `index.html`, `tools/verifier.mjs`, `tools/test-parcours.mjs`, y compris la bulle `js/memo.js`)
est géré par l'agent central, dépôt [nihongo-central](https://github.com/Sapeuri2/nihongo-central) : **ne pas le modifier ici**
(voir [MOTEUR.md](MOTEUR.md)). Ici, on ne modifie que le contenu : `data/` (dont `data/rappels.json`), `PROGRAMME.md`,
`tools/verifier-appli.mjs`, `tools/kanji.mjs`, `tools/contenu/`.

Avant chaque push : `node tools/verifier.mjs` et `node tools/test-parcours.mjs` (tout le parcours dans Chromium, format téléphone).

## Bulle « い / な / て » : adjectifs, passé poli, verbes

Une bulle **い/な** en bas à droite, sur toutes les pages, ouvre une antisèche illustrée (conjugaison des adjectifs en い et en な, faux い, passé poli でした / ました / ありました / かったです, verbes : groupe, forme ます, dictionnaire, forme て, erreurs interdites) et un quiz éclair de 10 questions.
Les thèmes (い / な, passé poli, verbes) se cochent dans la bulle : on peut ne travailler que les verbes.
Verbes : 65 verbes, 5 questions par verbe (dictionnaire → ます, ます → dictionnaire, dictionnaire → て, ます → て, quel groupe ?), plus des phrases en contexte. Pièges : faux groupe 2 (帰る…), 起きます ↛ 起く, 借ります → 借りて, 行って, paires 着る/切る, 入る/入れる, 始まる/始める, 開く/開ける, 出る/出す.
Dans chaque fenêtre de la bulle, un bouton **漢** affiche ou masque les furigana (même réglage que le bouton 漢 du haut).
Des **rappels surprise** surgissent pendant l'utilisation (souvent / normal / rarement / jamais, réglable dans la bulle) et ne se ferment qu'après une bonne réponse.
Les questions sont générées depuis `data/rappels.json` (adjectifs, noms et verbes pour le passé, verbes et phrases pour ます / dictionnaire / て, phrases fixes) : les mauvais choix sont les erreurs typiques (高いじゃありません, きれくない, 寒いでした, 降りでした, 高かったでした, いくない…), et ce qui est raté revient plus souvent.
Statistiques et réglage restent sur l'appareil (`nv-memo-v1`), sans synchro.
Pour ajouter un adjectif, un nom, un verbe ou une phrase : `data/rappels.json` (lire la note en tête du fichier : ne jamais proposer comme erreur une forme qui existe, comme 大きな ou 上手い).

## Lancer en local

```sh
python3 -m http.server 8000
# puis ouvrir http://localhost:8000
```

## Ajouter du contenu

1. Créer `data/n5/blocXX.json` (N5, blocs 1 à 8) ou `data/n4/blocXX.json` (N4, blocs 9 à 16) sur le modèle des blocs existants.
   Les blocs sont écrits avec les scripts de `tools/contenu/` : on modifie le script puis on le relance
   (`python3 tools/contenu/bloc16.py data/n4/bloc16.json`), plutôt que d'éditer le JSON à la main.
2. L'ajouter à la fin de la liste `blocks` dans `data/manifest.json`.
3. Vérifier : `node tools/verifier.mjs` (lance aussi `tools/verifier-appli.mjs`).
4. Le bloc qui précède un examen (blocs 2, 4, 6…) reçoit aussi ses questions de réflexion dans `examTest`.

Les identifiants (leçons, exercices) ne doivent jamais changer une fois publiés : la progression y est rattachée.
Rappels surprise N4 (bouton ⚡) : `data/rappels-n4.json`, écrit avec `python3 tools/contenu/rappels_n4.py data/rappels-n4.json --complet` (au moins 3 questions par leçon, ids `v4-rNNN` à ne jamais renuméroter).
N5 : leçons `v5-01`…`v5-40`, blocs `v5-b01`…`v5-b08`. N4 : leçons `v4-41`…`v4-80`, blocs `v4-b09`…`v4-b16`, questions d'examen `v4-x05`…`v4-x08`.

### Format d'une leçon

```jsonc
{ "id": "v5-01", "title": "Les gens",
  "words": [
    { "jp": "{大人|おとな}", "kana": "おとな", "fr": "adulte",
      "ex": "{大人|おとな}は{五百円|ごひゃくえん}です。", "exFr": "500 yens pour les adultes." }
  ],
  "sections": [ /* facultatif, après le tableau : comme dans la grammaire (h, p, ex, vocab) */ ],
  "pieges": ["mots proches, faux amis, lectures irrégulières…"],
  "exercises": [ /* voir ci-dessous */ ] }
```

### Format d'un exercice

```jsonc
// Choix (phrase à trous ＿, ou question dans "q")
{ "id": "v5-02-e02", "type": "choice", "uses": ["v5-01"],
  "q": "consigne (facultatif)", "jp": "{駅|えき}で{友|とも}だちに＿。", "fr": "traduction",
  "choices": ["{会|あ}います", "{見|み}ます", "{起|お}きます", "{飲|の}みます"], "a": 0, "explain": "explication" }

// Remise en ordre
{ "id": "v5-02-e17", "type": "order", "fr": "traduction",
  "tokens": ["コンビニ", "で", "{水|みず}", "を", "{買|か}います"],
  "alt": [["{水|みず}", "を", "コンビニ", "で", "{買|か}います"]] }
```

- `{漢字|かんじ}` affiche des furigana, `**texte**` met en gras.
- `words` s'affiche en tableau Mot / Lecture / Sens, avec la phrase d'exemple sous chaque mot. La colonne Lecture suit le réglage des furigana.
- Phrase à trous : la traduction reste cachée (« Voir la traduction ») jusqu'à la réponse (`hideBlankTranslation` dans `js/config.js`).
- Lecture d'un kanji : écrire le mot **sans** furigana dans `q` (`Comment se lit **大人** ?`), sinon la réponse est affichée.
- `uses` : les leçons **précédentes** que l'exercice mobilise en plus de la sienne.

### Règles de qualité (à respecter pour chaque exercice)

1. **Une seule bonne réponse en japonais.** Chaque mauvais choix doit rendre la phrase japonaise fausse ou absurde (ou incohérente avec le contexte japonais), sans compter sur la traduction. Si un autre mot marche aussi (たくさん / みんな, {行|い}く / {帰|かえ}る…), on change le distracteur ou on ajoute du contexte japonais (une deuxième phrase, から, un temps du verbe…).
2. **Du japonais naturel.** Pas de {私|わたし}は inutile, pas de répétitions maladroites, pas deux fois la même particule (で…で).
3. **Remise en ordre : tous les ordres naturels sont acceptés** (`alt`). Éviter les éléments qui peuvent se placer n'importe où.
4. **Nuances** : décrire la situation dans la consigne plutôt que de laisser la traduction trancher.
5. **Pas deux choix qui s'affichent pareil sans furigana** (écrire alors en kana).
6. **Kanji N5/N4 seulement** (liste dans `tools/kanji.mjs`, quelques N3 tolérés) ; sinon le mot s'écrit en kana.
7. **Grammaire du niveau de la leçon** dans les phrases d'exemple et les exercices (N5 pour les leçons 1–40, N4 pour les leçons 41–80).

`tools/verifier-appli.mjs` contrôle en plus : lecture (`kana`) = furigana du mot, phrase d'exemple qui contient le mot, mot déjà enseigné dans une autre leçon, kanji hors liste.
