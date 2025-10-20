# 📖 Chapitre 6 : Few-shot / Zero-shot / Meta-prompting

**Pages : 30 | Durée d'étude : 4-5 heures | Niveau : Avancé+**

## 🎯 Objectifs du Chapitre

À la fin de ce chapitre, vous saurez :

- [ ] Maîtriser le few-shot learning avec exemples optimisés
- [ ] Utiliser le zero-shot reasoning avec des patterns avancés
- [ ] Concevoir des meta-prompts (prompts qui génèrent prompts)
- [ ] Implémenter l'auto-amélioration de prompts
- [ ] Optimiser les performances avec techniques ensemblistes

---

## 6.1 — Few-Shot Learning : Apprendre par l'Exemple

### 📊 Spectre d'Apprentissage : Zero vs Few vs Many

```
ZERO-SHOT (Pas d'exemples):
Input: "Classifie cette phrase: 'J'adore ce produit'"
LLM: "Classification sans référence → Risque d'erreur élevé"
Fiabilité: 60-70%

---

FEW-SHOT (2-8 exemples):
Input: "Classifie [Exemple 1: positif], [Exemple 2: positif], 
       [Exemple 3: négatif]. Maintenant: 'J'adore ce produit'"
LLM: "Pattern reconnu + contexte → Réponse précise"
Fiabilité: 85-95%

---

MANY-SHOT / IN-CONTEXT LEARNING (9+ exemples):
Input: [20 exemples de contexte] + "Classifie cette phrase"
LLM: "Comprend les nuances complètes"
Fiabilité: 95%+ (mais coûteux en tokens)
```

### 🎯 Formule d'Efficacité du Few-Shot

```
Performance_Few_Shot = Qualité_Exemples × Pertinence × Format × (1 + Contexte)

EXEMPLE 1 - Mauvais Few-Shot:
  Qualité exemples: 0.5 (génériques)
  Pertinence: 0.4 (pas alignés au cas)
  Format: 0.3 (confus)
  Contexte: 0.2 (limité)
  = 0.5 × 0.4 × 0.3 × 1.2 = 0.072 (TRÈS FAIBLE)

EXEMPLE 2 - Bon Few-Shot:
  Qualité exemples: 0.95 (très clairs)
  Pertinence: 0.90 (alignés au domaine)
  Format: 0.95 (structure claire)
  Contexte: 0.85 (riche)
  = 0.95 × 0.90 × 0.95 × 1.85 = 1.50 (EXCELLENT)

GAIN: 1.50 / 0.072 = 20.8x amélioration! 🚀
```

### 🏗️ Architecture Few-Shot : 3 Patterns

#### Pattern 1: Linear Few-Shot
```
TEMPLATE:
"Voici des exemples pour classification:

EXEMPLE 1:
Input: [texte positif]
Output: POSITIF ✓

EXEMPLE 2:
Input: [texte positif]
Output: POSITIF ✓

EXEMPLE 3:
Input: [texte négatif]
Output: NÉGATIF ✗

Maintenant, classifie: '[texte test]'
Output:"

Efficacité: 85%
Coût: Bas
Complexité: ⭐⭐
```

#### Pattern 2: Hierarchical Few-Shot (Clustering)
```
TEMPLATE:
"Voici les catégories:

CATÉGORIE A (Exemple prototype):
- Exemple 1a: [cas typique]
- Exemple 1b: [cas limite]

CATÉGORIE B (Exemple prototype):
- Exemple 2a: [cas typique]
- Exemple 2b: [cas limite]

CATÉGORIE C:
- Exemple 3a: [cas typique]

Classifie: '[texte test]' → Réponse?"

Efficacité: 92%
Coût: Modéré
Complexité: ⭐⭐⭐
```

#### Pattern 3: In-Context Learning Avancé
```
TEMPLATE:
"Tu es un expert [domaine]. Apprends de ces patterns:

PATTERN 1 - Quand utiliser X:
  Contexte: [situation]
  Signal: [indicateur clé]
  Exemple: [cas]

PATTERN 2 - Quand utiliser Y:
  Contexte: [situation]
  Signal: [indicateur clé]
  Exemple: [cas]

...

Applique ces patterns au cas: '[nouveau cas]'
Raison: ?"

Efficacité: 95%+
Coût: Élevé
Complexité: ⭐⭐⭐⭐
```

### 💡 Exemple Concret : Classification de Sentiment

#### ❌ Mauvais Few-Shot (45% efficacité)
```
"Classifie en positif/négatif:
Exemple: 'Bon' → Positif
Exemple: 'Mauvais' → Négatif
Test: 'Le produit fonctionne mais c'est cher'"
```

#### ✅ Bon Few-Shot (92% efficacité)
```
"Classifie ce commentaire client en sentiment:

POSITIF (enthousiasme, recommandation):
- 'J'adore ce produit, c'est exactement ce qu'il me fallait!'
- 'Livraison rapide, qualité excellente. Très satisfait!'
- 'Meilleur achat de l'année, le recommande!'

NEUTRE (pas d'avis tranché):
- 'Le produit est OK, rien de spécial'
- 'Correspond à la description'
- 'Pas mal pour le prix'

NÉGATIF (déception, problème):
- 'Produit cassé à la réception, décevant'
- 'Qualité médiocre, prix trop élevé'
- 'Ne fonctionne pas comme annoncé'

Classifie ce commentaire:
'Le produit marche bien mais le prix est trop élevé par rapport à la qualité'

Classification:"
```

### 📊 Matrice : Nombre d'Exemples vs Efficacité

| Exemples | Efficacité | Tokens | Temps | Cas d'Usage |
|----------|-----------|--------|-------|-----------|
| 0 (zero-shot) | 65% | 50 | Rapide | Simple classification |
| 1-2 | 78% | 150 | 0.5s | Urgence |
| 3-5 | 88% | 300 | 1s | Balance qualité/coût |
| 6-10 | 93% | 500 | 2s | Mission-critique |
| 15+ | 96% | 1000+ | 3s+ | Précision maximale |
| 50+ | 97% | 5000+ | 10s+ | Rendement décroissant |

---

## 6.2 — Zero-Shot Reasoning : Penser sans Exemples

### 🧠 Chain-of-Thought (CoT) Zero-Shot

```
SIMPLE ZERO-SHOT (Pas de reasoning):
Input: "Quel est 47 × 23?"
Output: "1,081" (peut être faux!)
Fiabilité: 40%

---

CHAIN-OF-THOUGHT ZERO-SHOT (Reasoning):
Input: "Quel est 47 × 23? Pense étape par étape."
Output:
"Étape 1: 47 × 20 = 940
 Étape 2: 47 × 3 = 141
 Étape 3: 940 + 141 = 1,081"
Fiabilité: 95%

GAIN: 95% / 40% = 2.4x! 🎯
```

### 📋 Techniques Zero-Shot Avancées

#### Technique 1: Explicit Reasoning
```
PROMPT:
"Analyse cette situation et explique ton raisonnement:

SITUATION: Un startup SaaS avec:
- Revenue actuel: €100K/mois
- Croissance: 5% par mois
- Burn rate: €80K/mois
- Runway: 6 mois

QUESTION: Est-ce viable?

Raisonne étape par étape:
1. Calcule...
2. Analyse...
3. Conclut...

Réponse:"
```

#### Technique 2: Constrained Generation
```
PROMPT:
"Génère une réponse avec EXACTEMENT cette structure:

SITUATION: [résumé]
DONNÉES CLÉS: [3 points critiques]
ANALYSE:
  - Pro: [arguments favorables]
  - Contre: [objections]
DÉCISION: [oui/non/peut-être]
JUSTIFICATION: [1 phrase]

Applique à: [cas]"
```

#### Technique 3: Self-Criticism
```
PROMPT:
"Réponds à la question, puis critique ta réponse:

QUESTION: [question]

RÉPONSE INITIALE:
[ta réponse]

AUTOCRITIQUE:
Points forts: ?
Lacunes: ?
Biais potentiels: ?

RÉPONSE RÉVISÉE:
[version améliorée]"
```

### 💻 Code : Zero-Shot avec Temperature Tuning

```python
import openai

def zero_shot_reasoning(question: str, temp: float = 0.3) -> str:
    """
    Zero-shot reasoning avec temperature optimisée
    
    temp = 0.3: Logic/Math (déterministe)
    temp = 0.7: Créatif mais logique
    """
    response = openai.ChatCompletion.create(
        model="gpt-4",
        temperature=temp,
        messages=[{
            "role": "user",
            "content": f"""Résous ce problème en pensant étape par étape:

{question}

Format:
- Étape 1: [analyse]
- Étape 2: [déduction]
- Conclusion: [réponse]"""
        }]
    )
    return response.choices[0].message.content

# Utilisation
result = zero_shot_reasoning(
    "Si Marie a 3 pommes et reçoit 2 fois plus que Jean qui en a 1, combien en total?",
    temp=0.1  # Très déterministe pour math
)
print(result)
```

---

## 6.3 — Meta-Prompting : Prompts qui Génèrent Prompts

### 🔄 Concept : Le Prompt Qui S'Améliore Lui-Même

```
NIVEAU 1 - Prompt Simple:
Input: "Écris une email"
Output: [Email générée]

---

NIVEAU 2 - Meta-Prompt:
Input: "Crée un prompt pour générer des emails"
Output: 
"Tu es expert email marketer...
[Template de prompt complet]"

---

NIVEAU 3 - Self-Improving Meta-Prompt:
Input: "Améliore ce prompt:
[prompt v1]
Critères: [clarté, efficacité, ...]"
Output: "[prompt v2 amélioré]"

---

NIVEAU 4 - Recursive Meta-Prompt:
Input: "Améliore ton meta-prompt..."
Output: "[prompt v3 → v4 → v5...]"
= Amélioration continue ✨
```

### 🏗️ Architecture Meta-Prompting

```
┌──────────────────────────────────────────────┐
│          META-PROMPT ARCHITECTURE            │
├──────────────────────────────────────────────┤
│                                              │
│  LAYER 1: OBJECTIVE                          │
│  "Je dois créer un prompt pour [tâche]"     │
│        ↓                                     │
│  LAYER 2: CONSTRAINTS                        │
│  - Format: [structure]                       │
│  - Tone: [style]                             │
│  - Length: [taille]                          │
│        ↓                                     │
│  LAYER 3: EXAMPLES                           │
│  - Good: [exemple positif]                   │
│  - Bad: [exemple négatif]                    │
│        ↓                                     │
│  LAYER 4: EVALUATION                         │
│  - Criteria: [mesures de succès]             │
│  - Scoring: [note/10]                        │
│        ↓                                     │
│  LAYER 5: ITERATION                          │
│  - "Voici les erreurs: X, Y, Z"             │
│  - "Améliore en..."                          │
│        ↓                                     │
│  OUTPUT: Optimized Prompt                    │
│                                              │
└──────────────────────────────────────────────┘
```

### 💡 Exemple : Meta-Prompt pour Sales

#### ❌ Prompt v1 (Basique)
```
"Écris une email de vente"
```

#### 🔄 Meta-Prompt d'Amélioration
```
"Je dois améliorer cette email de vente:
[email v1]

Critères d'amélioration:
1. Hook accrocheur (1 ligne)
2. Value proposition claire (2 lignes)
3. Proof social (chiffres/témoignages)
4. CTA fort et urgence
5. Tone: Professionnel mais personnel

Analyse l'email actuelle:
- Points forts: ?
- Lacunes: ?

Génère une VERSION 2 améliorée:"
```

#### ⭐ Prompt v2 (Résultat Meta-Prompt)
```
"Écris une email de vente pour [produit] qui:
1. Démarre par un hook pertinent au persona
2. Explique la valeur en 1-2 phrases
3. Inclut une stat/preuve (ex: '95% satisfaits')
4. Finit par CTA urgent avec deadline
5. Ton: [professionnel mais empathique]

Format:
- Ligne 1: Hook
- Lignes 2-4: Value + Proof
- Ligne 5: CTA + Urgence

Exemple bon (à imiter): [...]
Exemple mauvais (à éviter): [...]

Génère pour: [contexte]"
```

### 📊 Formule d'Amélioration Meta-Prompting

```
Efficacité_Finale = Prompt_v1 + (Amélioration × Itérations)

EXEMPLE:
Prompt v1: 60% efficacité

ITÉRATION 1 (Meta-amélioration):
Amélioration: +15% (clarté)
Efficacité: 60% + 15% = 75%

ITÉRATION 2:
Amélioration: +12% (exemples)
Efficacité: 75% + 12% = 87%

ITÉRATION 3:
Amélioration: +6% (feedback)
Efficacité: 87% + 6% = 93%

ITÉRATION 4:
Amélioration: +2% (diminishing returns)
Efficacité: 93% + 2% = 95%

Total GAIN: 95% - 60% = +58% 🚀
(3-4 itérations = sweet spot)
```

---

## 6.4 — Prompt Optimization & Auto-Amélioration

### 🎯 Framework d'Optimisation

```
CYCLE D'OPTIMISATION (PDCA):

PLAN:
├─ Définir objectif
├─ Créer prompt v1
└─ Choisir métrique de succès

DO:
├─ Tester le prompt
├─ Mesurer performance
└─ Collecter feedbacks

CHECK:
├─ Analyser les erreurs
├─ Identifier patterns
└─ Évaluer vs baseline

ACT:
├─ Identifier improvements
├─ Itérer le prompt
└─ Documenter leçons

→ LOOP jusqu'à satisfaction
```

### 💻 Code : Prompt Optimizer Automatisé

```python
from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate

class PromptOptimizer:
    def __init__(self, task: str, llm=None):
        self.task = task
        self.llm = llm or OpenAI(temperature=0.7)
        self.best_prompt = None
        self.best_score = 0
        self.history = []
    
    def generate_prompt_v1(self) -> str:
        """Génère un prompt initial basé sur la tâche"""
        template = f"""Crée un prompt optimisé pour: {self.task}
        
Le prompt doit avoir:
1. Objectif clair
2. Exemples concrets
3. Contraintes explicites
4. Format structuré

Prompt:"""
        result = self.llm(template)
        return result
    
    def evaluate_prompt(self, prompt: str, test_input: str) -> float:
        """Évalue la qualité du prompt (0-1)"""
        test_template = f"""{prompt}
        
Input: {test_input}
Output:"""
        output = self.llm(test_template)
        
        # Critères d'évaluation simples
        clarity_score = 0.3 if len(prompt) > 100 else 0.1
        examples_score = 0.3 if "exemple" in prompt.lower() else 0.1
        structure_score = 0.4 if "\n" in prompt else 0.2
        
        return clarity_score + examples_score + structure_score
    
    def improve_prompt(self, current_prompt: str, score: float) -> str:
        """Génère une version améliorée du prompt"""
        improve_template = f"""Améliore ce prompt:
        
ACTUEL:
{current_prompt}

SCORE: {score}/1.0

Lacunes possibles: [analyse]

PROMPT AMÉLIORÉ:"""
        return self.llm(improve_template)
    
    def optimize(self, test_input: str, iterations: int = 3):
        """Boucle d'optimisation complète"""
        # Itération 1: Générer prompt initial
        prompt = self.generate_prompt_v1()
        
        for i in range(iterations):
            # Évaluer
            score = self.evaluate_prompt(prompt, test_input)
            self.history.append({"iteration": i, "score": score, "prompt": prompt})
            
            if score > self.best_score:
                self.best_score = score
                self.best_prompt = prompt
            
            print(f"Itération {i}: Score = {score:.2f}")
            
            # Améliorer
            if i < iterations - 1:
                prompt = self.improve_prompt(prompt, score)
        
        return self.best_prompt, self.best_score

# Utilisation
optimizer = PromptOptimizer(task="Classifier les sentiments")
best, score = optimizer.optimize(
    test_input="J'adore ce produit, très satisfait!",
    iterations=3
)
print(f"\nPrompt optimal (score: {score:.2f}):\n{best}")
```

### 📊 Tableau : Techniques d'Optimisation

| Technique | Effort | Gain | Meilleur Pour |
|-----------|--------|------|--------------|
| **Manual Iteration** | ⭐⭐⭐⭐ | +20-30% | Fine-tuning précis |
| **Few-Shot Addition** | ⭐⭐ | +15-25% | Classification |
| **CoT Addition** | ⭐⭐ | +10-20% | Math/Logic |
| **Prompt Templates** | ⭐⭐⭐ | +25-40% | Généralisation |
| **Auto-Optimization** | ⭐⭐⭐⭐⭐ | +30-50% | Large scale |

---

## 🎯 Exercices Progressifs

### ✏️ Exercice 1: Few-Shot Structuré (Facile, 20 min)

**Objectif:** Créer une classification few-shot pour emails

**Étape 1:** Identifier les catégories
```
- Support technique
- Ventes
- Feedback produit
- Spam
```

**Étape 2:** Créer 2 bons exemplaires par catégorie
```
SUPPORT TECHNIQUE:
- "Le login ne fonctionne pas, j'ai essayé 3 fois"
- "Problème de sync avec mon téléphone"

VENTES:
- "Avez-vous des forfaits annuels?"
- "Je suis intéressé par votre offre entreprise"
```

**Étape 3:** Tester avec 5 emails réels
```
Efficacité seul prompt: 65%
Efficacité few-shot: 92%
GAIN: +42% ✓
```

---

### ✏️ Exercice 2: Chain-of-Thought Zero-Shot (Moyen, 25 min)

**Objectif:** Implémenter CoT pour problème complexe

**Problème:** "Une startup avec €100K/mois revenue, 5% croissance mensuelle. À quel point (mois) atteindra €200K?"

**Sans CoT:**
```
Réponse: "7 mois" (peut être faux)
Fiabilité: 40%
```

**Avec CoT:**
```
Pense étape par étape:
1. Croissance: 5% = multiplicateur 1.05
2. Revenue mois 0: €100K
3. Revenue mois N = 100K × (1.05)^N
4. Cherche N où 100K × (1.05)^N = 200K
5. (1.05)^N = 2
6. N = log(2) / log(1.05) ≈ 14.2 mois

Réponse: 14-15 mois
Fiabilité: 95% ✓
```

---

### ✏️ Exercice 3: Meta-Prompting Complet (Avancé, 40 min)

**Objectif:** Créer une auto-amélioration de prompt

**Phase 1: Prompt Initial v1**
```
"Écris une proposition commerciale"
```

**Phase 2: Meta-Amélioration**
```
"Analyse le prompt: 'Écris une proposition commerciale'

Points faibles:
- Pas de contexte
- Pas d'exemples
- Format non spécifié

Génère VERSION 2:"
```

**Phase 3: Résultat Attendu (Prompt v2)**
```
"Écris une proposition commerciale pour [client B2B].

Inclure:
1. Hook personnalisé
2. Problème identifié
3. Votre solution unique
4. ROI estimé (chiffres concrets)
5. Timeline et CTA

Ton: Professionnel, consultative

Exemple bon format:
[template]

Génère pour: [contexte]"
```

**Phase 4: Mesurer Amélioration**
```
v1 efficacité: 45%
v2 efficacité: 78%
GAIN: +73% 🚀
```

---

## 📊 Synthèse du Chapitre

| Concept | Mécanisme | Gain | Application |
|---------|-----------|------|-------------|
| **Few-Shot** | Exemples + contexte | +20-30% | Classification |
| **Zero-Shot CoT** | Reasoning explicite | +2-3x | Math/Logic |
| **Meta-Prompting** | Prompts générateurs | +15-25% | Optimisation |
| **Auto-Improvement** | Boucle itérative | +30-50% | Scaling |
| **Ensemble Methods** | Multiple prompts | +10-15% | Robustesse |

---

## 🎯 Évaluation & Auto-Test

### ✓ Questions de Vérification

1. **Quel gain typique avec 3 bons exemples few-shot vs zero-shot?**
   - Réponse: +20-30% amélioration (de ~65% → 85-95%)

2. **Quand utiliser Chain-of-Thought?**
   - Réponse: Pour raisonnement logique, math, problèmes multi-étapes

3. **Qu'est-ce qu'un meta-prompt?**
   - Réponse: Un prompt qui génère ou améliore d'autres prompts

4. **Combien d'itérations pour sweet spot?**
   - Réponse: 3-4 itérations (rendement décroissant après)

5. **Différence few-shot vs in-context learning?**
   - Réponse: Few-shot = 2-8 ex; In-context = 9-50+ ex

---

## 📚 Références Croisées

**Liens vers d'autres chapitres:**
- → [Chapitre 3: Taxonomy](../Chapitre_3/Taxonomy_des_prompts.md#34--step-by-step-prompts-chain-of-thought)
- → [Chapitre 5: Agents & Chaining](../Chapitre_5/Prompt_chaining_et_agents.md#53--agents-autonomes-et-react-pattern)
- → [Chapitre 7: RAG Patterns](../Chapitre_7/Retrieval_Augmented_Generation.md) (à venir)
- → [Templates: Few-Shot Examples](../../05_Annexes/Templates_prompts_reutilisables.md#11--few-shot-learning-examples)
- → [Glossaire: Meta-prompting, CoT](../../05_Annexes/Glossaire_technique.md#m)
- → [Infographie #6: Prompt Anatomy](../../Syntheses_Visuelles/Infographies.md#-anatomie-du-prompt)

---

## 🚀 Prochain Chapitre

**Chapitre 7 - RAG (Retrieval-Augmented Generation)**

Apprenez à connecter vos prompts à des données externes :
- Architecture RAG complète
- Vector databases et embeddings
- Hybrid search strategies
- Production RAG systems

**À bientôt! 👋**
