# 📖 Chapitre 3 : Taxonomy des Prompts

**Pages : 20 | Durée d'étude recommandée : 2-3 heures**

## 🎯 Objectifs du Chapitre

À la fin de ce chapitre, vous saurez :

- [ ] Les 5 grandes catégories de prompts
- [ ] Quand utiliser quel type de prompt
- [ ] Comment combiner les types pour plus de pouvoir
- [ ] Les patterns avancés (chaîning, recursion, auto-correction)
- [ ] Comment adapter chaque type à vos besoins

---

## 3.1 — Les 5 Catégories Fondamentales

```
┌─────────────────────────────────────────────────────────┐
│            LES 5 TYPES DE PROMPTS ESSENTIELS            │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  1. INSTRUCTION PROMPTS                                 │
│     └─ "Fais ceci" - Commandes directes                │
│                                                         │
│  2. ROLE-BASED PROMPTS                                  │
│     └─ "Tu es un expert" - Prompts avec identité       │
│                                                         │
│  3. REFLECTION PROMPTS                                  │
│     └─ "Réfléchis et améliore" - Auto-critique         │
│                                                         │
│  4. STEP-BY-STEP PROMPTS                                │
│     └─ "Fais ça étape par étape" - Décomposition       │
│                                                         │
│  5. RECURSIVE PROMPTS                                   │
│     └─ "Applique ça itérativement" - Boucles           │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Impact Relatif

```
Performance par type (baseline = 1.0)

Instruction seul           ████░░░░░░ 1.0x (baseline)
+ Role                     ███████░░░ 2.5x
+ Few-shot                 ████████░░ 3.5x
+ Step-by-step (CoT)       █████████░ 4.5x
+ Reflection               ██████████ 5.5x
+ Recursive/Chaining       ██████████ 6.0x+

⚡ INSIGHT: Combiner les types = multiplicateur 5-6x!
```

---

## 3.2 — Instruction Prompts (Directives Simples)

### Qu'est-ce que c'est?

Un **instruction prompt** est une **commande directe** au modèle sans contexte élaboré.

```
Structure minimale:
[VERBE D'ACTION] + [OBJET] + [CONTRAINTES OPTIONNELLES]

Exemples:
"Résume ce texte" ← Très simple
"Écris un email marketing de 200 mots" ← Avec contrainte
"Traduis en français" ← Directif
"Génère 5 idées" ← Avec nombre
```

### Quand les Utiliser?

| Situation | Bon? | Raison |
|-----------|------|--------|
| Tâche simple, bien définie | ✅ | Pas besoin de contexte |
| Tâche complexe | ❌ | Manque de guidance |
| Production | ❌ | Trop variable |
| Prototypage rapide | ✅ | Teste l'idée vite |

### Exemples Concrets

#### ❌ Mauvais Instruction Prompt
```
"Écris un article"

Problèmes:
- Sujet pas clair (sur quoi?)
- Longueur pas spécifiée
- Audience pas définie
- Format pas spécifié
```

#### ✅ Bon Instruction Prompt
```
"Écris un article de blog de 1500 mots sur
l'impact de l'IA dans le marketing B2B.
Audience: PME marketing managers.
Format: 5 sections, chacune avec titre et 2-3 paragraphes.
Inclus: 2 statistiques clés, 1 étude de cas."
```

### Cas d'Usage Typiques

```
Extraction d'infos:        "Extrais les 5 pricing tiers"
Résumé simple:             "Résume en 50 mots"
Reformulation:             "Simplifie ceci"
Traduction:                "Traduis en allemand"
Génération basique:        "Génère 10 idées de noms"
```

---

## 3.3 — Role-Based Prompts (Prompts avec Identité)

### Qu'est-ce que c'est?

Un **role-based prompt** donne une **identité et une expertise** au modèle.

```
Structure:
"Tu es un [RÔLE] avec [EXPÉRIENCE].
Tu [CROYANCES/VALEURS].
[TÂCHE]"
```

### Le Pouvoir du Rôle

```
MÊME QUESTION, RÔLES DIFFÉRENTS:

"Génère une stratégie marketing"
→ Réponse générique (50% utile)

"Tu es un VP Marketing chez une startup SaaS
qui a grandi de $0 à $50M en 3 ans.
Tu crois que growth = product-market-fit + acquisition efficace.
Génère une stratégie marketing pour mon produit"
→ Réponse très spécifique (95% utile)

GAIN: 2x amélioration simplement en ajoutant un rôle!
```

### Catalogue de Rôles Efficaces

#### Rôles Génériques
```
Expert [DOMAINE]
Consultant [DOMAINE]
Auteur spécialisé en [DOMAINE]
Entrepreneur avec [EXPÉRIENCE]
```

#### Rôles Spécialisés
```
VP Marketing chez une startup SaaS
Développeur senior avec 10 ans d'expérience
Designer UX ayant travaillé chez [GRANDES ENTREPRISES]
Data scientist specialisé en ML
```

#### Rôles Hybrides
```
Product manager qui aime les données + design
Engineer qui a aussi une background en marketing
Data scientist devenu entrepreneur
```

### Exemples Concrets

#### Role: Expert Marketing
```
Tu es un expert marketing avec 15 ans d'expérience
chez les plus grandes marques mondiales (Coca-Cola, Apple, Nike).
Tu crois que le marketing = comprendre les émotions du client.
Tu as dirigé des campagnes avec budgets de $10M+.

Tâche: Crée une stratégie de lancement pour
un nouveau produit SaaS destiné aux PME.
Budget: $50K
Timeline: 3 mois
```

#### Role: Développeur Pragmatique
```
Tu es un développeur senior avec 8 ans d'expérience.
Tu détestes les over-engineering et les architectures complexes.
Tu crois que "le meilleur code est celui qui marche et que personne ne maintient".
Tu as construit 5 startups de zéro.

Tâche: Review ce code et donne-moi tes critiques franches.
Ignore les conventions, focus sur la clarté et la performance.
```

---

## 3.4 — Reflection Prompts (Auto-Critique et Amélioration)

### Qu'est-ce que c'est?

Un **reflection prompt** demande au modèle de **se critiquer lui-même** et d'améliorer sa réponse.

```
Structure:
1. Génère une réponse initiale
2. "Relise ta réponse et améliore-la"
3. Modèle revient avec version améliorée
```

### Pourquoi C'est Puissant?

```
Réponse initiale:         50% qualité (rapide, peut avoir des erreurs)
+ Reflection              85% qualité (self-aware, meilleur)
+ Reflection × 2          92% qualité (très bon)
+ Reflection × 3+         95%+ qualité (excellente)

PATTERN: 1 reflection = +30-40% de qualité!
```

### Types de Reflection

#### Type 1: Self-Editing
```
"Écris une proposition de produit.

Puis relis-la et:
- Corrige tout ce qui manque de clarté
- Vérifie la logique
- Ajoute des chiffres/proof si possible

Fournis la version améliorée."
```

#### Type 2: Self-Critique
```
"Fais une analyse SWOT du produit X.

Puis critique ton analyse:
- Quels biais y a-t-il?
- Où c'est trop optimiste/pessimiste?
- Quelles assomptions sont douteuses?

Fournis une analyse révisée."
```

#### Type 3: Multi-Perspective
```
"Écris un cas de vente pour mon produit (perspective client).

Puis regarde ça comme:
1. Un competitor (où est la faiblesse?)
2. Un investisseur (manque d'info?)
3. Un utilisateur skeptique (objections?)

Améliore ton cas de vente."
```

### Exemples Concrets

#### Reflection: Blog Post
```
Étape 1: "Écris un article blog sur l'IA et le marketing (500 mots)"

Étape 2: "Relise ton article et:
- Ajoute des chiffres/stats concrètes
- Améliore les transitions entre paragraphes
- Ajoute 1-2 exemples pratiques
- Veille que le ton est cohérent

Fournis la version 2."

Étape 3: "La version est bien. Maintenant réecris l'intro
pour être plus accrocheuse et engageante.
Regarde les intros de blog de [TOP 3 COMPETITORS]
et inspire-toi du style."

Résultat: Article 2-3x meilleur!
```

---

## 3.5 — Step-by-Step Prompts (Chain-of-Thought et Décomposition)

### Qu'est-ce que c'est?

Un **step-by-step prompt** force le modèle à **décomposer** le problème et le résoudre étape par étape.

### Pourquoi C'est Critique?

```
Problème complexe = besoin de décomposition

❌ Sans step-by-step:
Q: "Quel est le meilleur pricing pour mon produit?"
A: "$99/mois" ← Réponse rapide mais peut être fausse

✅ Avec step-by-step:
Q: "Quel est le meilleur pricing?
    Montre chaque étape:
    1. Analyse des competitors
    2. Calcul de la valeur client
    3. Estimation du CAC
    4. Recommandation"
A: [Détaillé, justifié, 5x plus utile]
```

### Le Modèle Chain-of-Thought (CoT)

```
Structure:
"Résous [PROBLÈME] étape par étape.

Étapes:
1. [Étape initiale]
2. [Traitement intermédiaire]
3. [Analyse]
4. [Conclusion]

Montre tous tes calculs/raisonnements."
```

### Exemples Concrets

#### CoT: Mathématiques
```
❌ Sans CoT:
"Si j'ai 100 clients et 5% de churn mensuel,
combien en aurais-je dans 6 mois?"

✅ Avec CoT:
"Si j'ai 100 clients et 5% de churn mensuel,
combien en aurais-je dans 6 mois?

Montre:
Mois 1: Churn = 5 clients, Fin = 95
Mois 2: Churn = ?, Fin = ?
... (jusque mois 6)

Formule utilisée: ?"
```

#### CoT: Analyse Stratégique
```
"Dois-je lancer mon produit en Europe ou en Asie?

Décompose:
1. Analyse du marché (TAM, croissance)
2. Compétition (qui sont les players?)
3. Coûts (acquisition, opérations)
4. Go-to-market facilité
5. Risques

Pour chaque critère, score 1-10.
Recommendation finale avec justification."
```

#### CoT: Coding
```
"Écris une fonction qui trie une liste.

Avant le code:
1. Explique l'algorithme
2. Analyse la complexité (Big O)
3. Identifie les edge cases
4. Plan d'approche

Puis le code avec commentaires."
```

### Amélioration: Few-Shot + CoT

```
"Résous ces problèmes étape par étape.

Exemple 1:
Q: 15 × 12?
A: 15 × 12 = 15 × (10 + 2) = 150 + 30 = 180

Exemple 2:
Q: 23 × 8?
A: 23 × 8 = (20 + 3) × 8 = 160 + 24 = 184

Maintenant résous:
Q: 17 × 19?"

Résultat: Pattern clear, modèle suit l'exemple.
```

---

## 3.6 — Recursive Prompts (Itération et Chaîning)

### Qu'est-ce que c'est?

Un **recursive prompt** applique le **même prompt itérativement** pour raffiner progressivement.

### Pattern 1: Progressive Refinement

```
Itération 1: Génère une première version
Itération 2: Critique et améliore
Itération 3: Optimise et finalise

Résultat: Qualité croissante à chaque itération
```

### Pattern 2: Prompt Chaining

```
Prompt 1: Génère les idées
  ↓
Prompt 2: Évalue et sélectionne les meilleures
  ↓
Prompt 3: Développe les top 3
  ↓
Prompt 4: Crée un plan d'action

Résultat: Workflow complet plutôt qu'un prompt unique
```

### Exemples Concrets

#### Recursive: Blog Post Refinement
```
ITÉRATION 1 - Draft:
"Écris un article sur l'IA. Max 1000 mots."

ITÉRATION 2 - Review:
"Améliore l'article pour:
- Clarté (explique concepts simples pour non-tech)
- Engagement (utilise analogies)
- Structure (ajoute une intro accrocheuse)"

ITÉRATION 3 - Polish:
"Relis et optimise pour:
- SEO (ajoute keywords naturellement)
- Call-to-action (fin de l'article)
- Style (ton cohérent)"

ITÉRATION 4 - Final:
"Traite les retours: [FEEDBACK UTILISATEUR]
Fournis la version finale."
```

#### Recursive: Product Strategy
```
ÉTAPE 1 - Brainstorm:
"Génère 10 idées de produit pour [MARKET]"

ÉTAPE 2 - Filtration:
"Évalue chaque idée sur:
- Marché (TAM)
- Faisabilité
- Compétition
Garde les top 3."

ÉTAPE 3 - Deep Dive:
"Pour chaque top 3:
- Cible de client idéale
- MVP features
- Positioning"

ÉTAPE 4 - Go/No-Go:
"Recommande laquelle builder.
Justifie avec données."
```

---

## 3.7 — Patterns Avancés et Combinaisons

### Pattern: RCAER (Role + Context + Action + Example + Reflection)

```
Tu es [ROLE].

Contexte: [BACKGROUND]

Tâche: [ACTION]

Exemple attendu: [EXAMPLE]

Puis améliore ta réponse:
1. Self-critique
2. Ajoute nuances
3. Adresse les objections
```

### Pattern: Prompt Engineering Prompt (Meta!)

```
"Tu es un expert en prompt engineering.
Je veux créer un prompt pour [TÂCHE].

Génère le prompt optimal qui:
1. Structure claire (System/Context/Instructions/Examples)
2. Évite les erreurs courantes
3. Maximise la qualité

Format: Fournis le prompt prêt à copier-coller."
```

### Pattern: Comparative Analysis

```
"Compare [OPTION A] vs [OPTION B]

Pour chaque critère:
1. [Critère 1]
2. [Critère 2]
3. [Critère 3]

Format:
| Critère | Option A | Option B | Vainqueur |
|---------|----------|----------|-----------|
| ... | ... | ... | ... |

Recommandation finale avec score."
```

---

## 📋 Tableau de Sélection Rapide

| Type | Meilleur Pour | Complexité | Coût | Qualité |
|------|---------------|-----------|------|---------|
| **Instruction** | Tâches simples | ⭐ | $ | ⭐⭐ |
| **Role-Based** | Guidance + expertise | ⭐⭐ | $ | ⭐⭐⭐ |
| **Few-Shot** | Patterns/calibration | ⭐⭐ | $ | ⭐⭐⭐ |
| **Step-by-Step** | Reasoning complex | ⭐⭐⭐ | $$ | ⭐⭐⭐⭐ |
| **Reflection** | Polishing/amélioration | ⭐⭐⭐ | $$ | ⭐⭐⭐⭐ |
| **Recursive** | Workflows multi-étapes | ⭐⭐⭐⭐ | $$$ | ⭐⭐⭐⭐⭐ |

---

## 🎯 Comment Choisir le Bon Type?

### Matrice de Décision

```
Question 1: C'est simple ou complexe?
├─ Simple → Instruction suffisant
└─ Complexe → Role + Step-by-step

Question 2: Besoin de guidance?
├─ Oui → Role-Based + Few-Shot
└─ Non → Instruction peut suffire

Question 3: Besoin de qualité maximale?
├─ Oui → Ajoute Reflection + Recursive
└─ Non → Simple suffit

Question 4: Multi-étapes?
├─ Oui → Recursive + Chaining
└─ Non → Single prompt ok
```

### Exemples de Workflow

#### Simple Task
```
Instruction seul
Température: 0.7
Max tokens: 500
```

#### Medium Task
```
Role-Based + Few-Shot
Température: 0.5
Max tokens: 1000
```

#### Complex Task
```
Role + Step-by-Step + Reflection (2-3 itérations)
Température: 0.3
Max tokens: 2000 par itération
```

#### Critical Task (Production)
```
Role + Few-Shot + Step-by-Step + Reflection + Validation
Température: 0.2
Multi-pass avec human review
```

---

## 📊 Synthèse du Chapitre

| Type | Structure | Utilité | Exemple |
|------|-----------|---------|---------|
| **Instruction** | [Verbe] + [Objet] | Basique | "Résume ça" |
| **Role-Based** | "Tu es..." + Tâche | Guid + Expertise | "Tu es CEO, stratégie..." |
| **Few-Shot** | 2-3 exemples + tâche | Pattern matching | "Exemple 1: A→B, 2: C→D, fais E→?" |
| **Step-by-Step** | "Étape par étape" | Reasoning | "Résous en 5 étapes" |
| **Reflection** | Générer + "Améliore" | Qualité | "Écris puis relis et améliore" |
| **Recursive** | Prompt chaîné × N | Workflow complet | "Brainstorm → Filtrer → Polisher" |

---

## 🎯 Checkpoint - Vérifiez Votre Compréhension

1. **Quel type de prompt produit la plus haute qualité?**
   - <span style="color:white;background-color:gray">Réponse: Recursive (Chaining + Reflection)</span>

2. **Comment le Few-Shot améliore-t-il la performance?**
   - <span style="color:white;background-color:gray">Réponse: Le modèle apprend le pattern des exemples plutôt que d'interpréter</span>

3. **Quand utiliser Step-by-Step?**
   - <span style="color:white;background-color:gray">Réponse: Pour les problèmes complexes qui nécessitent du raisonnement</span>

4. **Qu'est-ce que le Prompt Chaining?**
   - <span style="color:white;background-color:gray">Réponse: Appliquer plusieurs prompts séquentiellement pour un workflow complet</span>

5. **Combien de fois faire une Reflection?**
   - <span style="color:white;background-color:gray">Réponse: 1-3x. Plus = +30-40% qualité par itération, jusqu'à rendement décroissant</span>

---

## 📚 Ressources Complémentaires

### À Pratiquer
- Testez chaque type de prompt avec la même tâche
- Observez les différences de qualité
- Combinez les types pour vos cas spécifiques

### Templates
→ Consultez `05_Annexes/Templates_prompts_reutilisables.md` pour des templates de chaque type

### Outils
```python
# Template: Prompt Type Comparator
prompts = {
    "instruction": "Génère 5 idées",
    "role_based": "Tu es un entrepreneur. Génère 5 idées.",
    "few_shot": "Exemple: Idée A, B, C. Génère D, E.",
    "step_by_step": "Génère en 3 étapes: 1) Brainstorm 2) Évalue 3) Top 5"
}

for name, prompt in prompts.items():
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
    )
    print(f"{name}: {response.choices[0].message.content[:100]}...")
```

---

## 🚀 Prochain Chapitre

**Chapitre 4 - Conception Contexte & Rôles (Techniques Avancées)**

Maintenant que vous connaissez les types, apprenez à **concevoir des contextes et rôles optimaux** :
- Behavioral guidance du modèle
- Personas et styles linguistiques
- Formatage structuré avancé
- Maintien de cohérence long-terme

**À bientôt! 👋**
