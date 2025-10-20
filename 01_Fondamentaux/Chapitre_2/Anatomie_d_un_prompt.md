# 📖 Chapitre 2 : Anatomie d'un Prompt

**Pages : 20 | Durée d'étude recommandée : 2-3 heures**

## 🎯 Objectifs du Chapitre

À la fin de ce chapitre, vous saurez :

- [ ] Les 5 éléments fondamentaux d'un prompt structuré
- [ ] Comment le contexte affecte la performance
- [ ] Les paramètres critiques (température, top-p, max_tokens)
- [ ] Comment éviter les pièges courants
- [ ] Les patterns de best practices éprouvés

---

## 2.1 — La Structure Formelle d'un Prompt Optimal

### Le Modèle Mental

Un **prompt efficace** n'est pas du texte aléatoire. C'est une **construction précise** avec des éléments en ordre hiérarchique.

```
┌─────────────────────────────────────────────────────────┐
│              STRUCTURE OPTIMALE D'UN PROMPT             │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  ÉLÉMENT 1 : SYSTEM MESSAGE (Identité)                 │
│  ├─ Qui tu es                                           │
│  ├─ Ton expertise                                       │
│  └─ Ton rôle dans la conversation                      │
│                                                         │
│  ÉLÉMENT 2 : CONTEXTE (Background)                     │
│  ├─ Où sommes-nous?                                     │
│  ├─ Qui parle?                                          │
│  └─ Quels sont les constraints?                         │
│                                                         │
│  ÉLÉMENT 3 : INSTRUCTIONS (Task)                       │
│  ├─ Quoi faire exactement                              │
│  ├─ Comment le faire                                    │
│  └─ Ordre des étapes si pertinent                      │
│                                                         │
│  ÉLÉMENT 4 : EXEMPLES (Calibration)                    │
│  ├─ 2-5 exemples input/output                          │
│  └─ Patterns que le modèle doit suivre                 │
│                                                         │
│  ÉLÉMENT 5 : CONTRAINTES (Limites)                     │
│  ├─ Longueur maximale                                   │
│  ├─ Format obligatoire                                  │
│  └─ Ce qu'il NE faut PAS faire                         │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Ordre d'Importance (Impact sur Performance)

```
IMPACT RELATIF :

System Message    ████████████████████ 100% (critique)
Instructions      ███████████████      75%
Context          ████████████         60%
Examples         ██████████           50%
Constraints      ████████             40%

⚡ INSIGHT: Le System Message seul peut multiplier 
            la performance par 5-10x!
```

### Exemple Concret Complet

**Cas:** Vous voulez un assistant pour générer des idées marketing

```
=== SYSTÈME MESSAGE ===
Tu es un expert marketing stratégique avec 15 ans 
d'expérience. Tu penses de manière créative mais pragmatique. 
Ton objectif : aider à trouver les meilleures idées de 
campagne basées sur les données et la psychologie consommateur.

=== CONTEXTE ===
Mon entreprise : Startup de SaaS pour gestion de projets
Mon audience : PME (5-50 employés)
Mon budget marketing : Limité (~$5000/mois)
Mes contraintes : Timeline court (2 semaines avant lancement)

=== INSTRUCTIONS ===
Génère 5 idées de campagne marketing pour mon lancement.

Pour chaque idée, fournis:
1. Nom de la campagne
2. Concept central (1 ligne)
3. Canaux (email, social, ads, etc.)
4. Budget estimé
5. Résultat attendu (métriques)

=== EXEMPLES ===
Idée 1:
- Nom: "Day in the Life"
- Concept: Montrer comment les PME gagnent 2h par jour
- Canaux: LinkedIn video ads, email nurture
- Budget: $1500
- Résultat: 50+ signups

Idée 2:
- Nom: "Case Study Blitz"
- Concept: 3 études de cas de clients avant/après
- Canaux: Blog, guide PDF, retargeting
- Budget: $2000
- Résultat: 100+ leads qualified

=== CONTRAINTES ===
- Max 5 idées
- Budgets réalistes (pas plus de $2500/idée)
- Faisable en 2 semaines avec small team
- Focus sur acquisition, pas brand awareness
```

**Différence d'impact ?** Le prompt simple ("Donne-moi des idées marketing") produit du générique. Le prompt structuré produit du ciblé et actionnable.

---

## 2.2 — Le Rôle du Contexte, des Contraintes et du Ton

### Le Contexte : Votre Plus Grand Multiplicateur

Le contexte est **l'information-clé** qui transforme une réponse générique en réponse ciblée.

#### Types de Contexte

```
┌─────────────────────────────────────────────────────┐
│            TYPES DE CONTEXTE ESSENTIELS             │
├─────────────────────────────────────────────────────┤
│                                                     │
│ 1. CONTEXTE BUSINESS                                │
│    - Industrie, segment, taille d'entreprise       │
│    - Budget, timeline, ressources                  │
│    - Objectifs et KPIs                             │
│                                                     │
│    Example: "Je travaille dans le e-commerce,     │
│              revenue ~$2M/year, budget marketing   │
│              = $50K/trimestre"                     │
│                                                     │
│ 2. CONTEXTE AUDIENCE                                │
│    - Qui vont utiliser le résultat?               │
│    - Leur expertise/background                     │
│    - Leur problème à résoudre                      │
│                                                     │
│    Example: "Mon audience : Developers Python     │
│              avec 2-5 ans d'expérience, travaillant │
│              en startup"                           │
│                                                     │
│ 3. CONTEXTE TECHNIQUE                               │
│    - Constraints système (limites)                 │
│    - Compatibility requirements                    │
│    - Performance needs                             │
│                                                     │
│    Example: "Doit tourner sur machines avec 4GB    │
│              RAM, pas d'accès internet, Python 3.8+" │
│                                                     │
│ 4. CONTEXTE TEMPOREL                                │
│    - Timeline du projet                            │
│    - Urgence relative                              │
│    - Phases/étapes                                 │
│                                                     │
│    Example: "MVP en 2 semaines, puis itération     │
│              mensuelle pendant 3 mois"             │
│                                                     │
│ 5. CONTEXTE DE LIMITATION                           │
│    - Ce qui est PERMIS                             │
│    - Ce qui est INTERDIT                           │
│    - Ce qu'il faut ÉVITER                          │
│                                                     │
│    Example: "Pas de scraping, pas d'API calls      │
│              externes, données doivent rester      │
│              en-premise"                           │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Impact Mesurable du Contexte

**Même tâche, contextes différents :**

```
TÂCHE: "Écris un guide utilisateur pour mon produit"

Sans contexte:
→ Guide générique, 50 pages, pas adapté
→ Utilité : 30%

Avec contexte minimal:
"Pour une app mobile SaaS, utilisateurs : PME"
→ Guide mieux ciblé, 15 pages
→ Utilité : 60%

Avec contexte complet:
"App mobile SaaS de gestion de projets,
 utilisateurs = PME non-tech (40-50 ans),
 niveau d'expertise faible, besoin : onboarding rapide,
 budget formation = 0, pas de support humain dispo,
 faut que ça marche au premier essai"
→ Guide très ciblé, 8 pages, exemples locaux
→ Utilité : 95%

GAIN: 3x de valeur ajoutée simplement en ajoutant du contexte!
```

### Les Contraintes : Plus C'est Précis, Mieux C'est

Les contraintes ne limitent **pas** la créativité; elles la **focalisent**.

```
MAUVAIS CONTRAINT (trop vague):
"Écris un résumé"
← Le modèle ne sait pas quoi résumer!

BON CONTRAINT (très précis):
"Écris un résumé de 150 mots maximum,
 format: 1 phrase intro + 3 points clés + 1 action,
 style : professionnel mais accessible,
 audience : managers sans background technique"
← Le modèle sait exactement quoi faire
```

### Le Ton : Votre Voix Virtuelle

Le **ton** affecte la réception et l'impact de la réponse.

```
DIMENSIONS DU TON:

Formalité:
  0% Professionnel ←---SPECTRE---→ 100% Casual
  "Je procède à l'analyse"         "Let's dive in!"
  
Technicité:
  0% Simplifié ←---SPECTRE---→ 100% Expert
  "C'est comme un post-it"         "Algorithme O(n log n)"
  
Enthousiasme:
  0% Neutre ←---SPECTRE---→ 100% Enthousiaste
  "Les données montrent"           "C'est INCROYABLE!!!"
  
Créativité:
  0% Factuel ←---SPECTRE---→ 100% Créatif
  "Le prix est de $99"             "Un prix doux comme beurre!"
```

**Comment spécifier le ton :**

```python
# ❌ MAUVAIS
"Écris une description produit"

# ✅ BON
"Écris une description produit pour des millennials
 qui aiment l'humour et l'authenticité.
 Ton : conversationnel, léger, honnête (pas de bullshit).
 Évite : jargon tech, claims non-vérifiables, 
         ton corporate"
```

---

## 2.3 — Paramètres Essentiels (Température, Top-p, Max Tokens)

### Temperature (Créativité vs Déterminisme)

La **température** contrôle comment le modèle sélectionne le prochain token.

```
TEMPÉRATURE = 0.0 (Déterministe)
┌─────────────────────┐
│ ██████████░░░░░░░░░ │ Token 1 (90% de probabilité)
│ ░░░░░░░░░░░░░░░░░░░ │ Autres
└─────────────────────┘
→ Toujours le même token de plus haute probabilité

TEMPÉRATURE = 1.0 (Normal)
┌─────────────────────┐
│ ██████░░░░░░░░░░░░░ │ Token 1 (60%)
│ ████░░░░░░░░░░░░░░░ │ Token 2 (40%)
│ ░░░░░░░░░░░░░░░░░░░ │ Autres (quasi 0%)
└─────────────────────┘
→ Distribution native du modèle

TEMPÉRATURE = 2.0 (Très Créatif)
┌─────────────────────┐
│ ██░░░░░░░░░░░░░░░░░ │ Token 1 (20%)
│ ██░░░░░░░░░░░░░░░░░ │ Token 2 (20%)
│ ██░░░░░░░░░░░░░░░░░ │ Token 3 (20%)
│ ███░░░░░░░░░░░░░░░░ │ Token 4 (25%)
│ ░░░░░░░░░░░░░░░░░░░ │ Autres (15%)
└─────────────────────┘
→ Distribution très uniforme (beaucoup d'imprévisibilité)
```

#### Tableau de Sélection

| Température | Cas d'Usage | Exemple |
|-------------|-----------|---------|
| **0.0** | Faits, données, code, math | "Quel est le capital de la France?" |
| **0.3** | Production, reproductibilité | Code generation, API responses |
| **0.7** | Balancé par défaut | Articles, emails, conversations |
| **1.0** | Créativité modérée | Brainstorm, creative writing |
| **1.5+** | Maximum créativité | Poetry, fiction, ideation |

⚠️ **Attention :** Température > 1.5 = risque d'incohérence et erreurs

### Top-p (Nucleus Sampling)

**Top-p** contrôle la "diversité contrôlée". Le modèle cumule les tokens jusqu'à atteindre la probabilité cumulative de p%.

```
Top-p = 0.9:
┌─────────────────────┐
│ ██████░░░░░░░░░░░░░ │ Token 1 (60%)
│ ████░░░░░░░░░░░░░░░ │ Token 2 (25%) ← cumul = 85%
│ ██░░░░░░░░░░░░░░░░░ │ Token 3 (10%) ← cumul = 95% (dépasse 90%, exclu)
│ ░░░░░░░░░░░░░░░░░░░ │ Autres
└─────────────────────┘
← Peut sampler parmi Token 1, 2

Top-p = 0.5:
┌─────────────────────┐
│ ██████░░░░░░░░░░░░░ │ Token 1 (60%) ← cumul = 60% (dépasse 50%)
│ ░░░░░░░░░░░░░░░░░░░ │ Autres
└─────────────────────┘
← Ne peut sampler que Token 1 (plus strict)
```

#### Utilisation Pratique

| Top-p | Cas d'Usage | Note |
|-------|-----------|------|
| **0.3-0.5** | Très strict, production | Factoïde, données |
| **0.7-0.9** | Balancé (défaut) | Plupart des usages |
| **0.95-1.0** | Maximum diversité | Créativité haute |

💡 **Conseil:** Utilisez Top-p + Température ensemble pour plus de contrôle

```python
# Exemple :
temperature = 0.7   # Modérément créatif
top_p = 0.9         # Mais tokens cohérents seulement

# = Résultats créatifs mais sensibles
```

### Max Tokens (Longueur de Réponse)

**Max_tokens** = nombre maximum de tokens à générer.

```
max_tokens = 50:
→ Réponse très courte (environ 30-40 mots)

max_tokens = 500:
→ Réponse moyenne (300-400 mots)

max_tokens = 2000:
→ Réponse très longue (1500+ mots)
```

#### Impact sur le Coût

```
Coût API = (input_tokens + output_tokens) × prix_per_token

Example avec GPT-4:
Prompt: 1000 tokens
max_tokens: 100  → Coût ~$0.05
max_tokens: 500  → Coût ~$0.25
max_tokens: 2000 → Coût ~$1.00

📌 Astuce: Définir un max_tokens approprié économise 10-50%
```

### Tableau Récapitulatif

| Paramètre | Range | Par Défaut | Conseil |
|-----------|-------|-----------|---------|
| **Temperature** | 0.0-2.0 | 1.0 | Ajuster selon créativité voulue |
| **Top-p** | 0.0-1.0 | 1.0 | 0.9 souvent bon compromis |
| **Max Tokens** | 1-4000 | model-dependent | Définir selon longueur attendue |

---

## 2.4 — Exemples d'Erreurs Courantes et Comment les Éviter

### ❌ Erreur 1: Pas Assez de Contexte

```
MAUVAIS:
"Résume ce texte"

PROBLÈME:
→ Le modèle ne sait pas :
  - Qu'est-ce qu'il faut résumer?
  - Pour qui?
  - Longueur voulue?
  - Format?

BON:
"Résume ce document technique pour des managers
 non-techniques. Max 150 mots. Format : 3 points clés + 1 action.
 Évite le jargon. Style : clair et direct.
 
 Document:
 [texte]"
```

### ❌ Erreur 2: Instructions Ambiguës

```
MAUVAIS:
"Écris un email professionnel à un client"

PROBLÈME:
→ Ambigüité sur :
  - Quel client? Quel contexte?
  - Subject? Longueur?
  - Formal ou pas?
  - Appel à l'action?

BON:
"Écris un email de relance pour un client qui a
 abandonné son panier ($500). Objectif : le reconvertir
 (offrir 10% discount). Ton : amical mais professionnel.
 Longueur : 3 paragraphes. Subject court et percutant."
```

### ❌ Erreur 3: Pas d'Exemples (Few-Shot)

```
MAUVAIS:
"Classe les sentiments: positif ou négatif"
→ Peut classer différemment chaque fois

BON:
"Classe chaque phrase comme POSITIF ou NÉGATIF.

Exemples:
'J'adore ce produit!' → POSITIF
'C'est horrible' → NÉGATIF
'Franchement moyen' → NÉGATIF

Maintenant classe:
'Pas mal, mais pourrait être mieux'"
→ Le modèle suit le pattern d'exemples
```

### ❌ Erreur 4: Température Mal Choisie

```
❌ Mauvais choix:
temperature = 1.8  pour générer du code
→ Code peut être incohérent, syntaxe cassée

✅ Bon choix:
temperature = 0.3  pour générer du code
→ Code deterministe et syntaxiquement correct
```

### ❌ Erreur 5: Context Window Mal Géré

```
❌ Mauvais:
Prompt: 10,000 tokens
Max response: 5,000 tokens
Context window modèle: 8,000 tokens
→ ERREUR! 10,000 + 5,000 > 8,000

✅ Bon:
Prompt: 3,000 tokens
Max response: 2,000 tokens
Context window modèle: 8,000 tokens
→ OK! 3,000 + 2,000 < 8,000
```

---

## 2.5 — Best Practices et Patterns Éprouvés

### Pattern 1: The RCAE Framework

**R**ole - **C**ontext - **A**ction - **E**xample

```
Tu es [ROLE].

Contexte:
[CONTEXT]

Ta tâche:
[ACTION]

Exemple:
[EXAMPLE]
```

**Exemple Concret:**

```
Tu es un expert en stratégie de prix SaaS.

Contexte:
- Mon produit coûte $99/mois actuellement
- Mon taux de churn : 5%/mois
- Customer LTV: $1200
- Mes concurrents: $79-149/mois

Ta tâche:
Propose une stratégie de prix optimale qui :
1. Augmente le LTV de 20%
2. Réduit le churn de 1%
3. Est compétitive

Exemple de réponse attendue:
STRATÉGIE:
- Tier 1: $79 (acquisition)
- Tier 2: $129 (valeur)
- Tier 3: $299 (enterprise)
JUSTIFICATION: ...
```

### Pattern 2: Chain-of-Thought (CoT)

**Force le modèle à montrer son raisonnement étape par étape**

```
❌ Sans CoT:
"Résous: 8 × 7 = ?"
Réponse: "56" (peut être faux!)

✅ Avec CoT:
"Résous étape par étape: 8 × 7
Étape 1: 8 × 7 = 8 × (5 + 2) = 8×5 + 8×2
Étape 2: 8×5 = 40
Étape 3: 8×2 = 16
Étape 4: 40 + 16 = 56
Réponse: ?"

Réponse: "Réponse: 56" (plus fiable, expliqué)
```

### Pattern 3: Format Structuré (JSON)

**Contraindre la réponse à un format structure = parsing facile**

```
"Génère 3 idées de produit. Réponds en JSON.

{
  'ideas': [
    {
      'name': 'string',
      'description': 'string',
      'target_market': 'string',
      'estimated_revenue': 'number'
    }
  ]
}"

Résultat: JSON valide et parsable directement!
```

### Pattern 4: Persona-Based Prompting

**Donner une "personnalité" au modèle améliore les résultats**

```
❌ Générique:
"Donne-moi des conseils pour la productivité"

✅ Persona:
"Tu es Tim Ferriss, auteur de 'The 4-Hour Workweek'.
Tu penses que la productivité = faire moins mais mieux.
Donne-moi tes top 3 conseils pour une startup founder
qui travaille 80h/semaine."

Résultat: Plus spécifique, plus actif, aligned avec la persona
```

### Pattern 5: Reflection (Auto-Critique)

**Demander au modèle de se critiquer lui-même améliore la qualité**

```
"Écris une analyse des risques pour mon produit.

Puis, relise ton analyse et :
1. Identifie les 3 risques les plus réalistes
2. Critique ta propre analyse (où c'est trop optimiste?)
3. Ajoute 2-3 risques que tu aurais oubliés

Format:
ANALYSE ORIGINALE
---
AUTOCRITÉ
---
RISQUES ADDITIONNELS"

Résultat: Analyse bien plus nuancée et honnête!
```

---

## 📋 Checklist : Est-Ce que Mon Prompt Est Bon?

Avant d'envoyer un prompt en production, vérifiez :

- [ ] **Clarté** : Un enfant de 10 ans pourrait-il le comprendre?
- [ ] **Complétude** : Y a-t-il assez de contexte pour une réponse utile?
- [ ] **Exemples** : Y a-t-il 2-3 exemples d'input/output attendu?
- [ ] **Format** : Le format de réponse est-il explicite (JSON, HTML, bullets)?
- [ ] **Contraintes** : Les limites sont-elles claires (longueur, ce qu'on ne veut PAS)?
- [ ] **Température** : Adaptée au cas d'usage (0 = données, 1+ = création)?
- [ ] **Testabilité** : Peux-tu mesurer la qualité du résultat?

**Score :** ≥6/8 = Prêt pour production

---

## 🎯 Checkpoint - Vérifiez Votre Compréhension

1. **Quel élément d'un prompt a le plus d'impact sur la performance?**
   - <span style="color:white;background-color:gray">Réponse: System Message (100%)</span>

2. **Comment spécifier un ton sans l'expliciter littéralement?**
   - <span style="color:white;background-color:gray">Réponse: Via la persona/rôle + exemples</span>

3. **Quelle température pour du code production?**
   - <span style="color:white;background-color:gray">Réponse: 0.0-0.3 (déterministe)</span>

4. **Que faire si mon prompt dépasse le context window?**
   - <span style="color:white;background-color:gray">Réponse: Compresser/résumer le contexte, ou découper en plusieurs prompts</span>

5. **Quel est l'avantage du Few-Shot Learning?**
   - <span style="color:white;background-color:gray">Réponse: Le modèle apprend le pattern direct des exemples (vs explication verbale)</span>

---

## 📊 Synthèse du Chapitre

| Concept | Clé à Retenir |
|---------|---------------|
| **5 Éléments** | System → Context → Instructions → Examples → Constraints |
| **Ordre d'Impact** | System (100%) > Instructions (75%) > Context (60%) > Examples (50%) > Constraints (40%) |
| **Température** | 0-0.3 (faits), 0.7 (équilibré), 1.5+ (créativité) |
| **Top-p** | Complément de température, 0.9 par défaut bon choix |
| **Max Tokens** | Définir selon longueur attendue + budget |
| **Contexte** | Plus d'info = meilleures réponses (multiplicateur 3-5x) |
| **Few-Shot** | 2-3 exemples > 1000 mots d'explication |
| **Format** | JSON/HTML → Parsing facile + qualité meilleure |

---

## 📚 Ressources Complémentaires

### Templates à Réutiliser
→ Consultez `05_Annexes/Templates_prompts_reutilisables.md` pour des templates prêts à l'emploi

### Outils de Test
```python
# Tester différentes températures
for temp in [0.0, 0.7, 1.5]:
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=temp,
        max_tokens=500
    )
    print(f"Temp {temp}: {response.choices[0].message.content}")
```

---

## 🚀 Prochain Chapitre

**Chapitre 3 - Taxonomy des Prompts**

Maintenant que vous connaissez la structure, apprenez les **différents types de prompts** et quand les utiliser :
- Instruction Prompts
- Role-Based Prompts  
- Reflection Prompts
- Step-by-Step Prompts
- Recursive Prompts

**À bientôt! 👋**
