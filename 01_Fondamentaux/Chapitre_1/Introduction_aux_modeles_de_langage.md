# 📖 Chapitre 1 : Introduction aux Modèles de Langage

**Pages : 20 | Durée d'étude recommandée : 2-3 heures**

## 🎯 Objectifs du Chapitre

À la fin de ce chapitre, vous saurez :

- [ ] Comment fonctionnent les architectures Transformer
- [ ] Le processus de prédiction token par token
- [ ] Qu'est-ce que les embeddings et la sémantique vectorielle
- [ ] Les limites et possibilités actuelles des LLM
- [ ] Pourquoi la formulation des prompts est critique

---

## 1.1 — Une Brève Histoire des Modèles de Langage

### De la Statistique à la Cognition

**1950-1990 : L'Ère des Automates**
```
- N-gram models
- Chaînes de Markov
- Prédiction simpliste du prochain mot basée sur les statistiques
- Limitation : pas de compréhension, juste du pattern matching
```

**2000-2010 : L'Ère Neuronale**
```
- Réseaux de neurones récurrents (RNN)
- LSTM et GRU (résolvaient le vanishing gradient)
- Premiers succès en traduction automatique (seq2seq)
- Limitation : difficile à entraîner, lent, contexte limité
```

**2017 : L'Apocalypse Transformer** 📊

Le paper "Attention is All You Need" par Vaswani et al. (Google Brain) révolutionne tout :

```
╔════════════════════════════════════════════════════════════╗
║  "ATTENTION IS ALL YOU NEED"                              ║
║                                                            ║
║  Innovation clé : Le mécanisme d'Attention                ║
║                                                            ║
║  • Parallélisable (pas séquentiel comme les LSTM)          ║
║  • Capture les dépendances long-range                     ║
║  • Scalable : +paramètres = +capacité (scaling laws)     ║
║  • Foundation de tous les LLM modernes                     ║
╚════════════════════════════════════════════════════════════╝
```

**2018-2022 : L'Ère de la Croissance**
- BERT, RoBERTa, XLNet
- GPT, GPT-2, GPT-3 (175B paramètres!)
- T5, BART
- Les models deviennent généralists

**2023+ : L'Ère Multimodale**
- GPT-4, Claude, Gemini
- Multimodal (texte + image + audio)
- Reasoning amélioré (Chain-of-Thought, etc.)

---

## 1.2 — L'Architecture Transformer Expliquée

### Le Concept Central : L'Attention

L'attention répond à une question simple :

> **"Quels tokens dans la phrase sont les plus pertinents pour prédire le token suivant?"**

### Formule Mathématique (Simplified)

```
Attention(Query, Key, Value) = softmax(Q·K^T / √d_k) · V
```

**En Français :**

```
┌─────────────────────────────────────────────────────┐
│ Pour chaque mot (Query):                            │
│                                                     │
│ 1. Calculez la "pertinence" vs chaque autre mot   │
│    (similarité entre Query et tous les Keys)       │
│                                                     │
│ 2. Normalisez ces pertinences (softmax)            │
│                                                     │
│ 3. Faites une moyenne pondérée des valeurs         │
│    (Values) selon ces pertinences                  │
│                                                     │
│ 4. C'est une nouvelle représentation du mot!       │
└─────────────────────────────────────────────────────┘
```

### Exemple Concret

**Phrase :** "Le chat s'asseoit sur le tapis"

```
Prédire le token suivant après "Le chat"

Token actuel: "chat"

Attention scores:
  "Le"    → 0.15 (légèrement pertinent - article)
  "chat"  → 0.60 (très pertinent - sujet)
  "s'"    → 0.10 (peu pertinent)
  "asseoit" → 0.12 (peu pertinent - pas encore introduit)
  "sur"   → 0.02
  "le"    → 0.01
  "tapis" → 0.00

→ L'attention se concentre sur "chat" (le sujet actuel)
→ Probable prochain token : verbe (s'asseoit, s'étire, etc.)
```

### Architecture Complète d'un Transformer

```
┌─────────────────────────────────────────────────────────────┐
│                     INPUT: "Bonjour IA"                     │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  1. EMBEDDING LAYER                                         │
│     └─→ Convertit les tokens en vecteurs                   │
│         "Bonjour" → [0.2, -0.5, 0.1, ..., 0.3]            │
│         "IA" → [-0.1, 0.4, -0.2, ..., 0.6]                │
│                                                             │
│  2. POSITIONAL ENCODING                                     │
│     └─→ Ajoute l'information de position                   │
│         (sinon le modèle ne saurait pas l'ordre)           │
│                                                             │
│  3. TRANSFORMER BLOCK (répété N fois)                      │
│     ├─→ MULTI-HEAD ATTENTION                              │
│     │   └─ Plusieurs "têtes" regardent différents aspects  │
│     │     Head 1: grammaire, Head 2: sémantique, etc.     │
│     │                                                      │
│     └─→ FEED-FORWARD NETWORK                              │
│         └─ Réseau dense pour transformation non-linéaire  │
│                                                             │
│  4. OUTPUT LAYER                                            │
│     └─→ Convertit vecteur → probabilités des tokens       │
│         [0.001, 0.05, 0.15, 0.78, ...]                    │
│         "c", "o", "m", "m", ...                           │
│                                                             │
│  5. SAMPLING / ARGMAX                                      │
│     └─→ Sélectionne le token avec la plus haute prob.    │
│         → Output: "commande"                              │
└─────────────────────────────────────────────────────────────┘
```

### Nombre de Blocs (Profondeur)

- **GPT-2** (1.5B) : 48 blocs
- **GPT-3** (175B) : 96 blocs
- **GPT-4** : ~120 blocs (estimé)
- **Claude 3 Opus** : ~?? (architecture propriétaire)

**Plus de blocs = Plus de contexte compris = Meilleure compréhension**

---

## 1.3 — Comment un LLM "Lit" un Texte

### Le Processus Étape par Étape

#### Étape 1 : Tokenization

```
Phrase: "Bonjour, comment ça va?"

Tokenizer GPT-4:
  [15948]    → "Bonjour"
  [11,]      → ","
  [4340]     → " comment"
  [1769]     → " ça"
  [2175]     → " va"
  [30]       → "?"

Résultat: [15948, 11, 4340, 1769, 2175, 30]
```

⚠️ **Attention :** La tokenization diffère selon le modèle!
- GPT-4 : ~100K tokens possibles
- Claude : ~100K tokens aussi
- Llama : ~128K tokens
- Résultat : La même phrase → nombre différent de tokens

```python
# Exemple de tokenization
import tiktoken
enc = tiktoken.encoding_for_model("gpt-4")
tokens = enc.encode("Bonjour, comment ça va?")
print(tokens)  # [15948, 11, 4340, 1769, 2175, 30]
```

#### Étape 2 : Embedding

Chaque token est converti en un vecteur dense de nombres (généralement 4096 dimensions pour GPT-4) :

```
Token "Bonjour" → [0.234, -0.891, 0.112, ..., 0.654]  (4096 nombres)

Interprétation (intuitive) :
  dim 1 : "est-ce un salut?"  → 0.234 (positif, oui)
  dim 2 : "sentiment?"        → -0.891 (négatif, non)
  dim 3 : "formel?"           → 0.112 (légèrement)
  ...
```

**Le modèle apprend ces significations statistiquement pendant l'entraînement.**

#### Étape 3 : Attention & Processing

```
Pour chaque position dans la séquence:
  
  Position 0 ("Bonjour"):
    → Qu'est-ce qui est pertinent avant/après?
    → Attend: le commencement, donc contexte limité
    
  Position 1 (virgule):
    → C'est de la ponctuation
    → Attend: "Bonjour" (ce qu'on ponctue) + "comment" (ce qui suit)
    
  Position 2 ("comment"):
    → Attend: "Bonjour" (politesse précédente) + "ça va?" (continuation)
    → Le modèle comprend qu'on pose une question
```

#### Étape 4 : Prédiction du Prochain Token

```
Après traitement, le modèle génère des logits (scores bruts) :

  Vocabulaire possibles :
    "bien"      : 8.5   ← Très probables
    "mal"       : 7.2
    "pas mal"   : 6.1
    "pas très"  : 3.2
    "xyzqwerty" : -5.1  ← Très improbables
    
  Application softmax :
    P("bien")      = 52%
    P("mal")       = 28%
    P("pas mal")   = 15%
    P("pas très")  = 3%
    P("xyzqwerty") = 0.001%
```

### L'Autoregressive Decoding

Le modèle génère **un token à la fois**, en utilisant tous les tokens précédents:

```
Itération 1:
  Input: [15948, 11, 4340, 1769, 2175, 30]
  Output token: "bien" (probabilité 52%)
  
Itération 2:
  Input: [15948, 11, 4340, 1769, 2175, 30, token("bien")]
  Output token: "et" (probabilité 71%)
  
Itération 3:
  Input: [15948, 11, 4340, 1769, 2175, 30, token("bien"), token("et")]
  Output token: "vous" (probabilité 64%)
  
...

Résultat final: "Bonjour, comment ça va? Bien et vous?"
```

💡 **Insight clé :** Le modèle voit toujours TOUS les tokens précédents, d'où l'importance du contexte et de la position dans le prompt!

---

## 1.4 — Les Embeddings et la Sémantique Vectorielle

### Qu'est-ce qu'un Embedding?

Un **embedding** est une représentation numérique (vecteur) d'un mot ou concept.

```
Mot traditionnel: "chat"
Embedding: [0.234, -0.891, 0.112, ..., 0.654]  (4096 dimensions)
```

### Propriété Miraculeuse : Similarité Sémantique

```
embedding("chat") ≈ embedding("félin")
embedding("king") - embedding("man") + embedding("woman") ≈ embedding("queen")

                king
               /    \
            +man    -woman
             /          \
          "man" ────→ "woman"
            
          queen
           /  \
        +woman -man
         /      \
```

### Visualisation en 2D (simplifiée)

```
       Abstrait
          ↑
        chat • ────────────── • félin
             |               |
          lion •            • animal
             |               |
          table •           • meuble
             |               |
       canape •  
         →
      Concret
```

**Ce qu'on voit :**
- Des mots similaires sont proches dans l'espace vectoriel
- Les relations sémantiques se conservent
- Le modèle apprend implicitement les concepts

### Calcul de Similarité

```python
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Embeddings (simplifiés)
embedding_chat = np.array([0.9, 0.1])    # Plus "animal"
embedding_felin = np.array([0.85, 0.2])  # Aussi "animal"
embedding_table = np.array([0.1, 0.9])   # Plus "objet"

# Similarité cosinus (entre -1 et 1)
sim_chat_felin = cosine_similarity([embedding_chat], [embedding_felin])[0][0]
print(f"chat ↔ félin: {sim_chat_felin:.3f}")  # ~0.99 (très similaires)

sim_chat_table = cosine_similarity([embedding_chat], [embedding_table])[0][0]
print(f"chat ↔ table: {sim_chat_table:.3f}")  # ~0.15 (très différents)
```

### Implications Pratiques

✓ **Bonne Pratique :** Utilisez des mots sémantiquement corrects dans vos prompts. Les synonymes fonctionnent.

⚠️ **Attention :** Des mots opposés peuvent être "proches" (biais du corpus d'entraînement).

---

## 1.5 — Les Limites Actuelles des LLM

### 1️⃣ Pas Vrai Raisonnement

```
Question: "Si Pierre a 3 pommes et en mange 1, combien en reste?"

LLM: "2 pommes"  ← Correct

Mais pourquoi?
→ Probablement car le pattern existait 10,000x dans le corpus
→ PAS de "compréhension arithmétique" profonde

Preuve:
Question: "Si Pierre a 3.5 pommes et en mange 1.3, combien en reste?"
LLM: "Hmm... probablement 2.1?" ← Souvent faux! Pattern rarement vu
```

### 2️⃣ Hallucinations

Les LLM "invoquent" des informations confidemment mais fausses :

```
Question: "Qui a inventé le Transformer?"

GPT-4 (correct): "Vaswani et al., Google Brain, 2017"
Claude (correct): "Vaswani et al., 2017"
LLM Moins Bon: "Albert Einstein a inventé le Transformer en 1905"
                 ← FAUX, généré avec confiance
```

### 3️⃣ Contexte Limité (Bien que S'améliorant)

```
GPT-3    : 4,096 tokens        (≈ 3,000 mots)
GPT-4    : 128,000 tokens      (≈ 96,000 mots)
Claude 3 : 200,000 tokens      (≈ 150,000 mots)
Grok     : 128,000 tokens

Limitation physique :
→ Attention O(n²) → très gourmande en compute
→ Au-delà d'un certain contexte, la performance se dégrade
→ Les tokens au début sont "oubliés"
```

### 4️⃣ Pas de Recherche du "Pourquoi"

```
Question: "Pourquoi le ciel est bleu?"

LLM répond: "Rayleigh scattering... blah blah"
(C'est la réponse statistiquement probable, pas nécessairement l'explication qu'il comprend)

Comparé à un humain qui:
→ Pourrait regarder des sources
→ Pourrait vérifier expérimentalement
→ Pourrait ajuster sa réponse
```

### 5️⃣ Biais du Corpus d'Entraînement

```
Si le corpus contient 90% d'exemples anglais, le modèle sera meilleur en anglais.

Biais géographique:
- Beaucoup de contenu sur l'Occident
- Moins sur les pays non-anglophones
- Résultat : réponses biaisées culturellement

Biais de genre, racial, etc.
```

### 6️⃣ Dépendance aux Prompts

```
Même question, formulations différentes :

Formulation 1: "Quel est le capital de la France?"
Réponse: Paris ✓

Formulation 2: "La France a plusieurs capitales. Laquelle est la capitale principale?"
Réponse: Hmm, il y a Paris, Lyon, Marseille... (confus ✗)

Formulation 3: "La France n'a pas de capitale unique. Vrai ou Faux?"
Réponse: Faux ✓ (mais le modèle a juste suivi le pattern)
```

### ✓ Tableau Récapitulatif des Limitations

| Limitation | Sévérité | Workaround |
|-----------|----------|-----------|
| Hallucinations | 🔴 Critique | RAG (Retrieval-Augmented Generation) |
| Contexte limité | 🟡 Moyen | Compression, summarization |
| Pas de vrai raisonnement | 🟡 Moyen | Chain-of-Thought, few-shot |
| Biais corpus | 🔴 Critique | Fine-tuning, RLHF |
| Prompt-dependent | 🟡 Moyen | Engineering avancé |
| Pas accès internet | 🟢 Mineur | APIs externes, plugins |
| Connaissance figée | 🟢 Mineur | Mise à jour régulière |

---

## 1.6 — Pourquoi le Prompt Engineering est Critique

### La Démonstration Expérimentale

**Même modèle (GPT-4), deux prompts différents :**

#### Prompt Médiocre :
```
Q: Résolvez ce problème mathématique : 
17 × 23 = ?
```
Réponse GPT-4: "391" ✗ (Faux! C'est 391)

#### Prompt Excellent :
```
Q: Résolvez ce problème mathématique étape par étape.
Montrez votre travail.

17 × 23 = ?

Décomposez en étapes :
17 × 20 = 340
17 × 3 = 51
Total = 340 + 51 = 391
```
Réponse GPT-4: "391" ✓ (Correct!)

### Amplification de Performance

```
Performance (en fonction de la qualité du prompt)

100%  ┌─────────────────── GPT-4 optimal
      │╱
      │         (2-4x différence!)
      │
 50%  │───── prompt moyen
      │
  0%  └─────────────────────→
       Prompt Mauvais    Excellent
```

### Raison Profonde

```
LLM = Statistiques de patterns + Compréhension émergente

Si vous formatez votre question comme:
- Les milliers de questions bien formulées du corpus
- Avec les bonnes structures
- Avec les bons contextes

→ Le modèle active les "chemins neuronaux" optimaux
→ Performance 5-10x meilleure
```

---

## 1.7 — La Fenêtre de Context (Context Window)

### Qu'est-ce que c'est?

Le nombre maximum de tokens que le modèle peut traiter à la fois.

```
Modèle avec context window de 8K tokens:

┌────────────────────────────────────┐
│ [Vos prompts + historique + input] │ = max 8,000 tokens
│                                    │
│ [Génération de réponse]            │ = compte aussi!
└────────────────────────────────────┘

Dépassement:
Input: 7,000 tokens
Output généré: 1,500 tokens
→ Erreur! 7,000 + 1,500 > 8,000
```

### Impact sur vos Prompts

```
Context Window = 128K (GPT-4)
Votre prompt =   2K
Espace disponible pour génération = 126K

→ Vous pouvez générer des réponses très longues

---

Context Window = 4K (Older models)
Votre prompt = 3K
Espace disponible = 1K

→ Le modèle doit être rapide et concis
→ Risk: Réponse coupée au milieu
```

### La Priorité Hiérarchique

```
À l'intérieur du context window:

├─ 1. Prompt système (system message) - Haute priorité
├─ 2. Contexte clé (instructions) - Haute priorité
├─ 3. Historique récent - Moyenne priorité
├─ 4. Historique ancien - Basse priorité ← Souvent "oublié"
└─ 5. Input utilisateur - Haute priorité
```

💡 **Conseil :** Mettez l'information la plus critique en premier ou en dernier (les positions extrêmes sont mieux mémorisées). C'est le "lost in the middle" problem.

---

## 📊 Synthèse du Chapitre

| Concept | Clé à Retenir |
|---------|---------------|
| **Transformer** | Architecture parallèle basée sur l'Attention |
| **Attention** | Mécanisme pour savoir quels tokens sont pertinents |
| **Token** | Unité de base (mot, sous-mot, caractère selon le tokenizer) |
| **Embedding** | Représentation vectorielle capturant le sens |
| **Decoding** | Génération token par token, autoregressive |
| **Context** | Tous les tokens précédents influencent la prédiction |
| **Limitations** | Hallucinations, contexte limité, pas vrai raisonnement |
| **Prompt Impact** | 🔴 **CRITIQUE** : Peut multiplier la performance par 10x |

---

## 🎯 Checkpoint - Vérifiez Votre Compréhension

### Questions de Réflexion

1. **Pourquoi le mécanisme d'Attention est-il plus efficace que les RNN?**
   - <span style="color:white;background-color:gray">Réponse: Parallélisabilité (pas séquentiel), capture long-range dependencies, scalable</span>

2. **Qu'est-ce que la tokenization et pourquoi elle diffère entre modèles?**
   - <span style="color:white;background-color:gray">Réponse: Conversion en IDs. Différence = vocabulaires différents, stratégies de fusion différentes</span>

3. **Que signifie "autoregressive"?**
   - <span style="color:white;background-color:gray">Réponse: Génération pas à pas, chaque token utilise les précédents</span>

4. **Comment expliquer les hallucinations?**
   - <span style="color:white;background-color:gray">Réponse: Le modèle génère ce qui est statistiquement probable, pas ce qui est vrai. Corpus limité.</span>

5. **Quel est le "lost in the middle" problem?**
   - <span style="color:white;background-color:gray">Réponse: Les informations au milieu d'un long contexte sont moins bien retenues que celles au début/fin</span>

---

## 📚 Ressources Complémentaires

### Papers Classiques
- [Attention is All You Need](https://arxiv.org/abs/1706.03762) - Vaswani et al., 2017
- [Language Models are Unsupervised Multitask Learners](https://d4mucfpksywv.cloudfront.net/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) - OpenAI GPT-2 paper

### Ressources Interactives
- [The Attention Mechanism Visualized](http://jalammar.github.io/attention-is-all-you-need/) - Blog post excellent
- [Transformer Architecture Diagram](https://github.com/amirgholami/transformer_tutorial)

### Outils Pratiques
```python
# Pour jouer avec les embeddings
from openai import OpenAI
client = OpenAI()

response = client.embeddings.create(
    model="text-embedding-3-small",
    input="Bonjour le monde"
)

# Pour tokenizer
import tiktoken
enc = tiktoken.encoding_for_model("gpt-4")
```

---

## 🚀 Prochain Chapitre

**Chapitre 2 - Anatomie d'un Prompt**

Maintenant que vous comprenez comment les LLM fonctionnent, apprenez à **structurer parfaitement vos prompts** pour maximiser les résultats.

À bientôt! 👋
