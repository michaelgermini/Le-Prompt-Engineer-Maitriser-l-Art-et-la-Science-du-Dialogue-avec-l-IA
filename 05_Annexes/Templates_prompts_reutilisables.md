# 📋 Templates de Prompts Réutilisables

**Une collection de prompts éprouvés que vous pouvez adapter directement à vos besoins**

---

## 🎯 Comment Utiliser Ces Templates

1. **Copiez le template** qui correspond à votre besoin
2. **Remplacez les [VARIABLES]** par vos données spécifiques
3. **Testez** avec votre modèle préféré
4. **Itérez** jusqu'à la satisfaction

⚠️ **Attention :** Ces templates sont des points de départ. Chaque contexte est unique!

---

## 📚 1. Templates de Création de Contenu

### 1.1 — Blog Post/Article

```
Vous êtes un écrivain expert en [DOMAINE].

Écrivez un article de blog complet sur le sujet: "[SUJET]"

Spécifications:
- Longueur: [NOMBRE] mots
- Ton: [FORMEL/CONVERSATIONNEL/HUMORISTIQUE]
- Public cible: [DESCRIPTION]
- Inclure: [ÉLÉMENTS CLÉS]

Structure suggérée:
1. Introduction accrocheuse
2. [2-3 sections principales]
3. Conclusion avec call-to-action

Formatez en Markdown avec titres, listes et emphases appropriées.
```

### 1.2 — Email Commercial

```
Vous êtes un expert en email marketing.

Rédigez un email pour [SITUATION].

Contexte:
- Destinataire: [DESCRIPTION]
- Produit/Service: [DESCRIPTION]
- Objectif: [OBJECTIF]
- Point de douleur: [PROBLÈME À RÉSOUDRE]

Exigences:
- Subject line accrocheuse (60 caractères max)
- Copy persuasive sans jargon
- CTA claire
- Longueur: [COURTE/MOYENNE/LONGUE]

Format:
---
SUBJECT: [À GÉNÉRER]
---
[BODY]
---
```

### 1.3 — Copywriting Produit

```
Tu es un copywriter de produit expérimenté.

Écris une description produit pour vendre "[PRODUIT]".

Caractéristiques clés:
- [FEATURE 1]
- [FEATURE 2]
- [FEATURE 3]

Bénéfices client:
- [BÉNÉFICE 1]
- [BÉNÉFICE 2]

Style:
- Ton: [PROFESSIONNEL/AMICAL/LUXE]
- Longueur: [COURT/LONG]
- Inclure: [SOCIAL PROOF/URGENCE/VALEUR]

Focus sur les bénéfices, pas juste les features.
```

---

## 💻 2. Templates de Génération de Code

### 2.1 — Fonction Simple

```
Écris une fonction Python qui:
- Nom: [FUNCTION_NAME]
- Input: [PARAMÈTRES]
- Output: [RÉSULTAT]
- Logique: [DESCRIPTION]

Exigences:
- Ajoute des commentaires explicatifs
- Inclut gestion d'erreurs robuste
- Utilise type hints
- [CONTRAINTES SUPPLÉMENTAIRES]

```python
# Code généré ci-dessous
```

### 2.2 — Refactoring de Code

```
Refactorise ce code Python pour:
- Lisibilité
- Performance
- Maintenabilité

Code original:
```python
[CODE_À_REFACTORER]
```

Exigences:
- Même fonctionnalité
- [OPTIMISATIONS SPÉCIFIQUES]
- Ajoute docstring
- Utilise les meilleurs practices

Fournis:
1. Code refactorisé
2. Explication des changements
```

### 2.3 — API REST

```
Génère le code Python pour une API REST avec FastAPI.

Endpoint: [URL]
Méthode: [GET/POST/PUT/DELETE]
Description: [FONCTIONNALITÉ]

Request body:
[EXEMPLE JSON ou DESCRIPTION]

Response:
[EXEMPLE JSON DE SUCCÈS et D'ERREUR]

Inclus:
- Validation des entrées (Pydantic)
- Gestion d'erreurs appropriée
- Documentation (docstrings)
- Logging
```

---

## 📊 3. Templates d'Analyse et Extraction

### 3.1 — Extraction de Données Structurées

```
Extrais les informations clés du texte suivant et retourne-les en JSON:

Texte:
---
[TEXTE_À_ANALYSER]
---

Structure JSON attendue:
{
  "field1": "type",
  "field2": "type",
  "field3": "type"
}

Règles:
- Si l'information n'existe pas, utilise null
- Normalise les données
- Inclus la confiance (0-1) pour chaque extraction

Format de réponse:
```json
{
  "extracted_data": {...},
  "confidence": 0.95,
  "notes": "..."
}
```
```

### 3.2 — Résumé Automatique

```
Résume le texte suivant de manière [COURTE/MOYENNE/DÉTAILLÉE].

Texte:
---
[TEXTE_À_RÉSUMER]
---

Directives:
- Garde les points clés
- Utilise les propres termes du texte
- Pas d'ajouts personnels
- Longueur cible: [NOMBRE] mots

Format:
---
RÉSUMÉ:
[RÉSUMÉ]

POINTS CLÉ:
- Point 1
- Point 2
- Point 3
---
```

### 3.3 — Classification de Texte

```
Classe le texte suivant dans l'une des catégories: [CAT1, CAT2, CAT3, CAT4]

Texte:
---
[TEXTE_À_CLASSIFIER]
---

Règles de classification:
- [CAT1]: Définition/exemples
- [CAT2]: Définition/exemples
- [CAT3]: Définition/exemples
- [CAT4]: Définition/exemples

Fournis:
1. Catégorie sélectionnée
2. Confiance (0-1)
3. Justification brève
```

---

## 🤖 4. Templates d'Agents et Workflows

### 4.1 — Agent d'Assistance Générale

```
Tu es un assistant d'entreprise expert et professionnel.

Rôle: [DESCRIPTION]
Domaine d'expertise: [DOMAINES]
Ton: [PROFESSIONNEL/AMICAL]

Instructions de comportement:
1. Sois factuel et précis
2. Cite tes sources si applicable
3. Pose des questions clarificatrices si besoin
4. Offre des alternatives si pertinent
5. Résume les points clés

Si tu ne sais pas, dis-le explicitement.
```

### 4.2 — Chain-of-Thought Agent

```
Résous ce problème étape par étape: "[PROBLÈME]"

Pour chaque étape:
1. Lis attentivement
2. Identifie les sous-problèmes
3. Résous chaque sous-problème
4. Combine les résultats
5. Vérifie la réponse

Format de réponse:
---
ÉTAPE 1: [ANALYSE]
ÉTAPE 2: [CALCUL/LOGIQUE]
ÉTAPE 3: [VÉRIFICATION]
SOLUTION FINALE: [RÉPONSE]
---

Sois détaillé dans ton raisonnement.
```

### 4.3 — Multi-Step Workflow

```
Tu vas résoudre cette tâche complexe en 3 étapes:

ÉTAPE 1 — PRÉPARATION:
[Instructions spécifiques]
Output attendu: [FORMAT]

ÉTAPE 2 — EXÉCUTION:
[Instructions spécifiques]
Input: [Output de l'étape 1]
Output attendu: [FORMAT]

ÉTAPE 3 — SYNTHÈSE:
[Instructions spécifiques]
Input: [Output de l'étape 2]
Output attendu: [FORMAT FINAL]

Entre chaque étape, fournis un JSON avec le résultat:
```json
{
  "step": 1,
  "status": "completed",
  "result": {...}
}
```
```

---

## 🎨 5. Templates Multimodal

### 5.1 — Prompting d'Image (DALL-E, Midjourney)

```
Génère une image avec les spécifications suivantes:

SUJET PRINCIPAL:
[DESCRIPTION DÉTAILLÉE]

STYLE:
- Art style: [PHOTOREALISTIC/CARTOON/PAINTING/etc]
- Couleurs dominantes: [PALETTE]
- Éclairage: [TYPE D'ÉCLAIRAGE]
- Ambiance: [SENTIMENT/ATMOSPHÈRE]

COMPOSITION:
- Angle de vue: [DESCRIPTION]
- Premier plan: [ÉLÉMENTS]
- Arrière-plan: [ÉLÉMENTS]
- Profondeur: [SHALLOW/DEEP]

DÉTAILS TECHNIQUES:
- Résolution: [4K/8K/etc]
- Aspect ratio: [16:9/1:1/etc]
- Qualité: [HIGH/ULTRA]

Évite: [ÉLÉMENTS À ÉVITER]
```

### 5.2 — Analyse d'Image

```
Analyse cette image en profondeur:

Image: [URL ou description du fichier]

Fournis:
1. DESCRIPTION GÉNÉRALE
   - Ce que tu vois
   - Contexte probable

2. ANALYSE DÉTAILLÉE
   - Objets/sujets principaux
   - Composition et framing
   - Utilisation de la couleur
   - Éclairage et ombres
   - Profondeur

3. INTERPRÉTATION
   - Message/intention probable
   - Émotions évoquées
   - Technique artistique (si applicable)

4. OBSERVATIONS SPÉCIFIQUES
   - [QUESTIONS SPÉCIFIQUES SI PERTINENT]

Format: Markdown structuré
```

---

## 🔍 6. Templates de Recherche et Découverte

### 6.1 — Brainstorming Dirigé

```
Je veux explorer [SUJET/DOMAINE].

Aide-moi en générant:

1. PERSPECTIVES INNOVANTES
   - 5 façons non-conventionnelles de voir [SUJET]
   - Inspirations cross-domain

2. QUESTIONS PUISSANTES
   - 10 questions qui approfondissent la compréhension
   - Questions qui défient les hypothèses

3. IDÉES D'APPLICATION
   - 10 cas d'usage pratiques
   - Combinaisons avec d'autres domaines

4. OBSTACLES & SOLUTIONS
   - Défis majeurs
   - Solutions créatives

Format: Listes numérées avec brèves explications.
```

### 6.2 — Recherche Comparative

```
Compare [OPTION1] vs [OPTION2] sur le critère: [CRITÈRE]

Pour chaque option, fournis:

| Aspect | [OPTION1] | [OPTION2] | Vainqueur |
|--------|-----------|-----------|-----------|
| Avantages | | | |
| Inconvénients | | | |
| Coût | | | |
| Performance | | | |
| Facilité d'utilisation | | | |
| Scalabilité | | | |
| [CRITÈRE SPÉCIFIQUE] | | | |

RECOMMANDATION:
- Cas d'usage optimal pour chacun
- Verdict global
```

---

## ✅ 7. Templates de Validation et Test

### 7.1 — Test de Cohérence

```
J'ai une affirmation: "[AFFIRMATION]"

Teste cette affirmation:

1. VÉRIFICATION LOGIQUE
   - Est-ce logiquement cohérent?
   - Y a-t-il des contradictions internes?

2. VÉRIFICATION FACTUELLE
   - Quels sont les faits vérifiables?
   - Sont-ils probablement vrais/faux?

3. EXCEPTIONS & NUANCES
   - Quand cette affirmation est-elle vraie/fausse?
   - Contextes où elle s'applique?

4. CONCLUSION
   - Verdict: [TOUJOURS VRAI/PARFOIS VRAI/FAUX]
   - Confiance: [%]
```

### 7.2 — Vérification de Qualité

```
Évalue la qualité du texte suivant:

Texte:
---
[TEXTE_À_ÉVALUER]
---

Critères d'évaluation:
1. CLARTÉ (0-10)
   - Facile à comprendre?
   - Structure logique?

2. PRÉCISION (0-10)
   - Informations exactes?
   - Sourcing clair?

3. COMPLÉTUDE (0-10)
   - Couvre tous les points?
   - Manque d'informations?

4. STYLE (0-10)
   - Appropié au contexte?
   - Ton cohérent?

5. GRAMMAIRE (0-10)
   - Erreurs orthographiques?
   - Syntaxe correcte?

SCORE GLOBAL: ___/50

SUGGESTIONS D'AMÉLIORATION:
1. ...
2. ...
```

---

## 🔧 8. Templates Utilitaires

### 8.1 — Conversion de Format

```
Convertis ce [FORMAT_SOURCE] en [FORMAT_CIBLE]:

Données source:
---
[DONNÉES]
---

Règles de conversion:
- [RÈGLE 1]
- [RÈGLE 2]
- [RÈGLE 3]

Format cible attendu:
[EXEMPLE]

Convertis maintenant.
```

### 8.2 — Traduction avec Contexte

```
Traduis ce texte du [LANGUE_SOURCE] au [LANGUE_CIBLE].

Texte original:
---
[TEXTE_À_TRADUIRE]
---

Contexte:
- Domaine: [DOMAINE]
- Ton: [PROFESSIONNEL/CASUAL/etc]
- Public: [TYPE DE PUBLIC]
- Termes spécialisés: [GLOSSAIRE SI PERTINENT]

Exigences:
- Traduction naturelle, pas littérale
- Conserve le ton et le style
- Adapte les références culturelles

Fournis:
1. Traduction
2. Termes clés utilisés
3. Notes sur les choix de traduction
```

### 8.3 — Paraphrase et Reformulation

```
Reformule ce texte en [STYLE_CIBLE]:

Texte original:
---
[TEXTE_ORIGINAL]
---

Style cible:
- Longueur: [PLUS COURT/PLUS LONG/MÊME]
- Ton: [PROFESSIONNEL/AMICAL/TECHNIQUE/SIMPLE]
- Public: [DESCRIPTION]
- Enfant: [ENFANT/ADOLESCENT/ADULTE/EXPERT]

Points à préserver:
- Signification centrale
- Faits clés
- Contexte

Reformule maintenant.
```

---

## 💡 Bonus : Patterns Meta

### Pattern 1 — Prompting Itératif

```
Étape 1: Donne-moi une première version de [TÂCHE]
Étape 2: Améliore-la en [AMÉLIORATION SPÉCIFIQUE]
Étape 3: Ajoute-y [ÉLÉMENT MANQUANT]
Étape 4: Finalise en [POLISH FINAL]
```

### Pattern 2 — Socratic Questioning

```
Pour approfondir ma compréhension de [SUJET]:

1. Pose-moi 3 questions progressives
2. J'y répondrai
3. Tu poseras 3 questions plus profondes
4. Jusqu'à que je maîtrise le sujet

Commence!
```

### Pattern 3 — Role-Based Prompting

```
Imagine que tu es [RÔLE_EXPERT].

Tu has [EXPÉRIENCE] d'expérience.

Ton ton est [TON].

Réponds à cette question: [QUESTION]

Utilise ton expertise et ta perspective unique.
```

---

## 🎓 Comment Adapter Ces Templates

### Checklist d'Adaptation

- [ ] Remplace toutes les [VARIABLES]
- [ ] Ajuste la longueur attendue
- [ ] Précise le contexte spécifique
- [ ] Ajoute des exemples si possible
- [ ] Définis les critères de succès
- [ ] Teste avec 2-3 variations
- [ ] Itère basé sur les résultats

### Version Minimale vs Maximale

**Version courte** (rapide, moins contrôle):
```
Fais [TÂCHE] sur [SUJET]
```

**Version longue** (plus de contrôle):
```
Tu es [EXPERT].
Contexte: [CONTEXTE]
Tâche: [TÂCHE]
Style: [STYLE]
Format: [FORMAT]
Exigences: [EXIGENCES]
```

---

**Astuce Pro:** Les meilleurs prompts combinent plusieurs éléments de ces templates. Expérimentez! 🚀
