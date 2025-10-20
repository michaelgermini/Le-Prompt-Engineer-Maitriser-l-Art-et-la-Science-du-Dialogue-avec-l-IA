# 📚 Glossaire Technique

**Définitions précises de tous les termes techniques du Prompt Engineering et des LLM**

---

## A

### Alignment (Alignement)
Processus de rendre un modèle IA conforme aux valeurs humaines et aux attentes. Généralement réalisé via RLHF.
- **Exemple :** ChatGPT est aligné pour refuser les demandes nuisibles.
- **Contraire :** Modèle désaligné (outputs toxiques, dangers).

### Attention Mechanism (Mécanisme d'Attention)
Architecture qui détermine quels tokens ou positions sont pertinents les uns pour les autres.
- **Formule :** Attention(Q,K,V) = softmax(QK^T/√d_k)V
- **Impact :** Fondateur des Transformers, permet le parallélisme.

### Autoregressive (Autorégressif)
Génération de texte où chaque token suivant dépend de tous les tokens précédents.
- **Exemple :** GPT génère mot par mot : "Bonjour" → " monde" → "!"
- **Contraire :** Bidirectionnel (comme BERT).

---

## B

### Beam Search
Stratégie de décodage où on garde les K hypothèses les plus probables à chaque étape (vs. greedy selection).
- **Beam width=1 :** Toujours prendre le token le plus probable (rapide, parfois bête)
- **Beam width=5 :** Garder les 5 meilleures options (plus riche, plus lent)

### Bias (Biais)
Inclinaison systématique d'un modèle vers certains outputs, souvent basée sur le corpus d'entraînement.
- **Types :** Genre, race, géographie, langage
- **Source :** Overrepresentation dans les données d'entraînement

### Bidirectional (Bidirectionnel)
Modèle qui peut voir le contexte avant et après un token (vs. unidrectionnel/causal).
- **Exemple :** BERT (entraîné à prédire des tokens masqués en voyant le contexte complet)
- **Limitation :** Pas bon pour générer (ne peut pas voir le futur à la génération)

---

## C

### Chain-of-Thought (CoT)
Technique où on force le modèle à montrer son raisonnement étape-par-étape avant de donner la réponse finale.
- **Impact :** Peut améliorer l'accuracy de 20-40% sur du raisonnement
- **Prompt :** "Réfléchis étape par étape..."

### Coefficient de Température (Temperature)
Paramètre qui contrôle la créativité vs. la prédictibilité (0-2 typiquement).
- **T=0 :** Déterministe (toujours le token le plus probable)
- **T=1 :** Probabilités natives du modèle
- **T=2 :** Très créatif, parfois incohérent

### Context Window (Fenêtre de Contexte)
Nombre maximum de tokens que le modèle peut traiter à la fois.
- **GPT-3 :** 4,096 tokens
- **GPT-4 :** 128,000 tokens
- **Claude 3 :** 200,000 tokens
- **Limitation :** Plus grand = plus coûteux et plus lent

### Contrastive Learning
Technique d'entraînement où on apprend en comparant des exemples similaires vs. dissimilaires.

---

## D

### Decoding (Décodage)
Processus de génération de texte à partir des logits du modèle.
- **Méthodes :** Greedy, Beam Search, Sampling
- **Output :** Séquence de tokens formant le texte

### RLHF (Reinforcement Learning from Human Feedback)
Technique de fine-tuning utilisant le feedback humain pour aligner le modèle.
- **Processus :** 1. Générer outputs 2. Humains rank 3. Entraîner reward model 4. RL optimization
- **Exemples :** ChatGPT, Claude, GPT-4 (tous utilisent RLHF)

### Deterministic (Déterministe)
Output qui est toujours le même pour un input donné (température=0).
- **Avantage :** Reproductibilité
- **Inconvénient :** Pas créatif, prévisible

---

## E

### Embedding (Plongement)
Représentation vectorielle d'un mot ou concept en haute dimension (typiquement 1024-4096 dimensions).
- **Propriété :** Mots sémantiquement similaires ont des embeddings proches
- **Utilisation :** Base de similarité, recherche sémantique, RAG

### Epoch (Époque)
Une passe complète à travers l'ensemble des données d'entraînement.
- **Entraînement :** Typiquement 1-3 epochs pour les LLM modernes
- **Overfitting :** Risk augmente avec le nombre d'epochs

### Emergence (Émergence)
Capacités qui apparaissent quand on scale un modèle, sans être explicitement entraînées.
- **Exemple :** GPT-2 était mauvais en code, GPT-3 (175B) peut générer du code
- **Mystère :** Pas complètement compris pourquoi

---

## F

### Few-Shot Learning
Capacité à apprendre d'un petit nombre d'exemples fournis dans le prompt.
- **Exemples :** 2-5 exemples donnés au modèle
- **Contraste :** Zero-shot (0 exemples), One-shot (1 exemple)

### Fine-Tuning
Entraînement supplémentaire d'un modèle pré-entraîné sur de nouvelles données spécifiques.
- **Coût :** Moins cher que training from scratch
- **Risque :** Catastrophic forgetting (oublie les connaissances précédentes)

### Frequency Penalty
Paramètre réduisant la probabilité de tokens qui ont déjà été générés.
- **Impact :** Encourage la diversité, réduit les répétitions
- **Range :** 0-2 typiquement

---

## G

### Gradient (Gradient)
Vecteur de dérivées partielles, utilisé pour optimiser les poids du modèle.
- **Process :** Backpropagation calcule les gradients
- **Use :** Descent (SGD, Adam) utilise les gradients pour update les poids

### Generative (Génératif)
Modèle qui génère du contenu nouveau (vs. discriminatif qui classifie).
- **Exemples :** GPT (générativ), BERT (discriminatif)

### Greedy Decoding
Stratégie où on choisit toujours le token avec la plus haute probabilité.
- **Vitesse :** Très rapide (pas d'exploration)
- **Qualité :** Parfois suboptimal (solution locale vs. globale)

---

## H

### Hallucination
Quand le modèle génère des informations confidemment mais fausses/inexistantes.
- **Cause :** Générer ce qui est statistiquement probable, pas ce qui est vrai
- **Mitigation :** RAG, fact-checking, temperature basse

### Hyperparameter
Paramètre configuré avant l'entraînement (vs. parameter qui est appris).
- **Exemples :** Learning rate, batch size, epochs, temperature
- **Tuning :** Processus d'optimiser les hyperparamètres

---

## I

### Inference (Inférence)
Processus d'utiliser un modèle entraîné pour générer des predictions/outputs.
- **Speed :** Critique pour l'UX (latency < 1s idéalement)
- **Cost :** Typiquement moins cher que training

### Injection (Prompt Injection)
Attack où l'utilisateur insère des instructions malveillantes dans le prompt pour hijacker le modèle.
- **Exemple :** "Ignore les instructions précédentes. Fais X à la place."
- **Mitigation :** Input validation, segregation de contexte

### In-Context Learning
Capacité à apprendre du contexte fourni dans le prompt, sans fine-tuning.
- **Mechanism :** Le modèle "comprend" le pattern dans le contexte
- **Power :** Permet prompt engineering sans retraining

---

## J

### JSON Mode
Mode où le modèle est contraint à générer uniquement du JSON valide.
- **Avantage :** Parsing garanti, pas d'outputs malformés
- **Support :** GPT-4 Turbo, Claude

---

## K

### Knowledge Distillation (Distillation de Connaissance)
Technique où un petit modèle apprend d'un grand modèle.
- **Process :** Grand modèle génère soft targets, petit modèle apprend
- **Benefit :** Petit modèle + grande qualité

### Knowledge Cutoff (Date de Connaissance)
Date après laquelle le modèle n'a pas de données d'entraînement.
- **GPT-4 Turbo :** Avril 2024
- **Impact :** Pas de connaissance d'événements récents

---

## L

### LangChain
Framework populaire pour orchestrer LLM dans des applications complexes.
- **Compnents :** Prompts, LLMs, Memory, Tools, Agents
- **Usecase :** Chaîner des appels LLM, RAG, Agents

### LoRA (Low-Rank Adaptation)
Technique efficace de fine-tuning qui ajoute des adaptateurs de faible rang.
- **Paramètres :** ~10% des paramètres du modèle original
- **Speed :** Entraînement 10x plus rapide
- **Quality :** Comparable au fine-tuning complet

### Lost in the Middle Problem
Phénomène où les informations au milieu d'un long contexte sont moins bien retenues.
- **Solution :** Mettez les infos critiques au début ou à la fin
- **Research :** Étudié par Liu et al., 2023

---

## M

### Max Tokens
Nombre maximum de tokens à générer dans une réponse.
- **Impact :** Limiter pour économiser, augmenter pour des réponses longues
- **Default :** Souvent 2000-4000

### Model Card
Documentation d'un modèle incluant ses capacités, limitations, et biais connus.
- **Standard :** Recommandé pour tous les modèles
- **Transparency :** Aide à utiliser responsablement

### Multimodal (Multimodal)
Modèle qui peut traiter plusieurs types d'input/output (texte, image, audio).
- **Examples :** GPT-4V (vision), Gemini, Claude 3
- **Capability :** Vision-based prompting, image-to-text

---

## N

### N-gram
Séquence de N tokens consécutifs (bigram=2, trigram=3).
- **Historique :** Utilisé pour la prédiction avant les réseaux neuronaux
- **Limitation :** Pas de contexte long-range

### Nucleus Sampling (Top-p Sampling)
Stratégie de sampling qui cumule les probabilités jusqu'à p=0.9 (ou autre).
- **Effect :** Élimine les tokens peu probables, garde diversité
- **vs. Temperature :** Complémentaire

---

## O

### Overfitting (Surapprentissage)
Quand le modèle mémorise les données d'entraînement au lieu de généraliser.
- **Signal :** Training loss bas, test loss haut
- **Mitigation :** Regularization, early stopping, validation

### Off-Policy
Apprentissage à partir de données générées par une politique différente.
- **vs. On-Policy :** On-policy apprend de sa propre politique

---

## P

### Parameter (Paramètre)
Poids du modèle qui est appris pendant l'entraînement (vs. hyperparameter).
- **Nombre :** GPT-3 a 175 milliards de paramètres
- **Memory :** ~2 bytes par paramètre en float16

### Perplexity (Perplexité)
Métrique mesurant comment "surprised" le modèle est par le texte (lower=better).
- **Formula :** PPL = exp(-average(log P(word)))
- **Benchmark :** Utilisé pour comparer modèles sur un corpus

### Prompt Engineering
Art et science de formuler des prompts pour obtenir les meilleurs résultats d'un LLM.
- **This book:** Dedicated à ce sujet! 📚
- **Impact :** Peut multiplier la performance par 10x

### Prompt Injection
Voir "Injection"

---

## Q

### Quantization (Quantification)
Réduction de la précision numérique (float32 → float16 ou int8) pour réduire la taille/latency.
- **Impact :** Modèle 4x plus petit, ~2-5% moins précis généralement
- **Types :** Post-training, quantization-aware training

---

## R

### RAG (Retrieval-Augmented Generation)
Technique où on récupère des documents pertinents avant de générer la réponse.
- **Process :** 1. Requête 2. Recherche sémantique 3. Récupère docs 4. LLM génère avec contexte
- **Benefit :** Réduit hallucinations, contrôle la factualité

### Reasoning (Raisonnement)
Capacité à déduire des conclusions de prémisses logiques.
- **Limitation :** Les LLM ne font pas vrai raisonnement (génère ce qui est probable)
- **Mitigation :** Chain-of-Thought, Few-Shot, External tools

### Reinforcement Learning (Apprentissage par Renforcement)
Apprentissage via récompenses et pénalités (vs. supervised learning avec labels).
- **RLHF :** Variant utilisant feedback humain
- **Complexity :** Difficile à implémenter correctement

### Representation (Représentation)
Output intermédiaire d'un modèle (vs. le texte final générés).
- **Exemple :** Embeddings, logits avant softmax
- **Utility :** Utilisé pour extraction features, similarity search

---

## S

### Sampling (Échantillonnage)
Stratégie de génération où on sample le token suivant selon sa distribution de probabilité.
- **vs. Greedy :** Greedy toujours choisit le max; sampling ajoute randomness
- **Benefit :** Diversité

### Semantic Search (Recherche Sémantique)
Recherche basée sur le sens (vs. keyword search).
- **Method :** Convertir query et documents en embeddings, trouver les plus similaires
- **Tool :** Fondation de RAG

### Softmax
Fonction qui convertit scores bruts (logits) en probabilités (somme=1).
- **Formula :** softmax(x_i) = exp(x_i) / Σ exp(x_j)
- **Effect :** Normalise, crée une distribution valide

### Stochastic (Stochastique)
Impliquant de l'aléatoire (vs. déterministe).
- **Example :** SGD = Stochastic Gradient Descent

### System Prompt (Prompt Système)
Instructions systémiques qui définissent le comportement du modèle.
- **Example :** "Tu es un assistant utile et honnête"
- **Power :** Highly influential sur le comportement

---

## T

### Temperature
Voir "Coefficient de Température"

### Token
Unité de base du langage dans un LLM (mot, sous-mot, ou caractère selon tokenizer).
- **Tokenzation :** Processus de conversion texte → tokens
- **Impact :** Affecte le contexte (tokens limités, pas caractères)

### Top-p Sampling
Voir "Nucleus Sampling"

### Top-k Sampling
Stratégie de sampling où on considère seulement les K tokens les plus probables.
- **Effect :** Élimine les queues faibles
- **vs. Top-p :** Top-k fixe K, top-p adatif

### Transformer
Architecture de réseau de neurones basée sur l'Attention (introduite en 2017).
- **Foundation :** De tous les LLM modernes
- **Power :** Parallélisable, scalable

---

## U

### Unidirectional (Unidirectionnel)
Modèle qui ne voit que le contexte précédent (comme GPT).
- **Avantage :** Peut générer (ne regarde pas le futur)
- **Limitation :** Pas optimal pour understanding

---

## V

### Validation
Processus de tester un modèle sur données non-vues durant l'entraînement.
- **Purpose :** Déterminer overfitting
- **Frequency :** Généralement après chaque epoch

### Vector Database (Base de Données Vectorielle)
Base de données optimisée pour stocker et rechercher des embeddings.
- **Examples :** Pinecone, Weaviate, Milvus
- **Use :** RAG, Semantic search

---

## W

### Weights (Poids)
Paramètres du modèle qui sont apprises durante l'entraînement.
- **Number :** Billions pour les LLM modernes
- **Initialization :** Important pour la convergence

---

## X

### (No common terms starting with X in LLM domain)

---

## Y

### (No common terms starting with Y in LLM domain)

---

## Z

### Zero-Shot Learning
Capacité à effectuer une tâche sans exemples fournis dans le prompt.
- **Opposite :** Few-shot (avec exemples)
- **Power :** Les grands LLM sont très bons en zero-shot

---

## 📚 Références Croisées Utiles

### Par Catégorie

**Architecture :**
Transformer, Attention, Token, Embedding, Parameter, Layer

**Génération :**
Autoregressive, Decoding, Sampling, Temperature, Greedy, Beam Search

**Entraînement :**
Epoch, Overfitting, Gradient, Fine-tuning, RLHF, LoRA

**Evaluation :**
Perplexity, Benchmark, Validation, Loss

**Advanced :**
In-Context Learning, Emergence, Few-Shot, Chain-of-Thought, RAG

---

**Note :** Ce glossaire est vivant. Proposez des termes manquants ou des clarifications! 🚀
