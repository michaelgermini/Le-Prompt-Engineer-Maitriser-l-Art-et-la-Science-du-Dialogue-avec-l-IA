# 📖 Chapitre 5 : Prompt Chaining & Agents

**Pages : 30 | Durée d'étude : 4-5 heures | Niveau : Avancé+**

## 🎯 Objectifs du Chapitre

À la fin de ce chapitre, vous saurez :

- [ ] Architec turer un système de prompts chaînés
- [ ] Concevoir et implémenter des agents autonomes
- [ ] Gérer la mémoire et le contexte persistant
- [ ] Orchestrer des workflows IA complexes
- [ ] Déployer en production avec LangChain/AutoGen

---

## 5.1 — Architecture du Prompt Chaining

### 📊 Modèle Conceptuel : Le Pouvoir du Chaînage

```
SINGLE PROMPT (Limitation):
Input → [LLM] → Output ❌ Limité à une seule action
         ↑
    1 réponse statique
    Pas d'évolution
    Pas de logic complexe


PROMPT CHAINING (Puissance):
Input → [LLM 1] → Output 1
         ↓ (Input suivant)
         [LLM 2] → Output 2
         ↓
         [LLM 3] → Output 3
         ↓
    Final Output ✅ Workflows complexes
                  ✅ Itération & amélioration
                  ✅ Logic programmable
```

### 🔄 Flux de Chaînage : 3 Architectures

#### Architecture 1: Sequential Chain (Linéaire)
```
[Prompt 1] → Output 1
    ↓
[Prompt 2] (reçoit Output 1) → Output 2
    ↓
[Prompt 3] (reçoit Output 2) → Output 3
    ↓
FINAL RESULT

Cas d'usage:
✓ Brainstorm → Évaluer → Raffiner
✓ Extraire → Analyser → Synthétiser
✓ Planifier → Exécuter → Valider
```

#### Architecture 2: Branching Chain (Conditionnelle)
```
[Prompt 1] → Output 1
    ↓
    IF Output 1 contains "X" → [Prompt 2A] → Result A
    ELSE                   → [Prompt 2B] → Result B
    ↓
[Prompt 3] (unification) → FINAL RESULT

Cas d'usage:
✓ Routing automatique
✓ Décisions basées sur contenu
✓ A/B testing de prompts
```

#### Architecture 3: Parallel Chain (Parallèle)
```
Input → [Prompt 1] → Output 1
     → [Prompt 2] → Output 2  (parallèle)
     → [Prompt 3] → Output 3
        ↓
    [Aggregator] → COMBINED OUTPUT

Cas d'usage:
✓ Perspectives multiples
✓ Voting/consensus
✓ Diversité de réponses
```

### 📈 Calcul d'Efficacité du Chaînage

**Formule d'Impact:**

```
Impact_Total = Complexité_Résolue + Qualité_Itérative + Context_Accumulation

Exemple 1 - Single Prompt:
  Complexité: 0.4 (limité)
  Qualité: 0.5 (first-pass)
  Context: 0.3 (pas d'évolution)
  = 0.4 + 0.5 + 0.3 = 1.2 (baseline)

Exemple 2 - 3-Prompt Chain:
  Complexité: 0.95 (décomposé)
  Qualité: 0.85 (itéré 3x)
  Context: 0.90 (accumule)
  = 0.95 + 0.85 + 0.90 = 2.70

GAIN: 2.70 / 1.2 = 2.25x amélioration! 🚀

Avec 5 prompts: Impact ≈ 4.0x
Avec 10 prompts: Impact ≈ 6.0x+ (rendement décroissant après)
```

### 💡 Exemple Concret : Chaîne de Création de Contenu

#### ❌ Single Prompt (30% efficace)
```
"Écris un article marketing"
```

#### ✅ 3-Prompt Chain (85% efficace)
```
PROMPT 1 - Brainstorm:
"Génère 5 angles pour un article sur 'AI for SMB'"

PROMPT 2 - Structure:
"Basé sur ces angles [Outputs 1], crée une structure
d'article avec intro accrocheuse, 3 sections, conclusion"

PROMPT 3 - Rédaction & Polish:
"Écris l'article complet. Format: Markdown.
Ajoute: stats, exemples, CTA. Ton: professionnel-accessible"
```

#### ⭐ 5-Prompt Chain (95% efficace)
```
PROMPT 1 - Research:
"Fais un benchmark: competitor articles sur ce sujet"

PROMPT 2 - Angles:
"Basé sur le benchmark, propose 5 angles différenciants"

PROMPT 3 - Structure:
"Crée une structure SEO-optimisée"

PROMPT 4 - Rédaction:
"Écris le contenu complet avec exemples"

PROMPT 5 - Optimisation:
"Améliore pour: SEO, engagement, conversions.
Ajoute CTA. Critique-toi et améliore."
```

---

## 5.2 — Orchestration Multi-Prompts avec LangChain

### 🏗️ Architecture LangChain : Les Composants

```
┌────────────────────────────────────────────────────────┐
│              LANGCHAIN ARCHITECTURE                    │
├────────────────────────────────────────────────────────┤
│                                                        │
│  LEVEL 1: INPUTS                                      │
│  ├─ User Input                                        │
│  ├─ Variables                                         │
│  └─ Context from memory                              │
│        ↓                                              │
│  LEVEL 2: PROMPTS                                     │
│  ├─ PromptTemplate                                    │
│  ├─ System message                                    │
│  └─ Dynamic variables                                │
│        ↓                                              │
│  LEVEL 3: MODELS                                      │
│  ├─ LLM (OpenAI, Anthropic, etc)                     │
│  ├─ Embedding models                                 │
│  └─ Tool models                                      │
│        ↓                                              │
│  LEVEL 4: CHAINS                                      │
│  ├─ LLMChain                                          │
│  ├─ SequentialChain                                   │
│  ├─ ConversationChain                                │
│  └─ Custom chains                                    │
│        ↓                                              │
│  LEVEL 5: AGENTS                                      │
│  ├─ ReActAgent                                        │
│  ├─ Memory                                            │
│  └─ Tools/Functions                                  │
│        ↓                                              │
│  OUTPUT: Structured result                           │
│                                                        │
└────────────────────────────────────────────────────────┘
```

### 💻 Code : Exemple Sequential Chain

```python
from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain, SequentialChain

llm = OpenAI(temperature=0.7)

# PROMPT 1: Brainstorm
prompt1 = PromptTemplate(
    input_variables=["topic"],
    template="Génère 5 idées pour un article sur: {topic}"
)
chain1 = LLMChain(llm=llm, prompt=prompt1, output_key="ideas")

# PROMPT 2: Structure (reçoit les ideas)
prompt2 = PromptTemplate(
    input_variables=["ideas"],
    template="Crée une structure d'article basée sur: {ideas}"
)
chain2 = LLMChain(llm=llm, prompt=prompt2, output_key="structure")

# PROMPT 3: Rédaction (reçoit la structure)
prompt3 = PromptTemplate(
    input_variables=["structure"],
    template="Écris l'article complètement: {structure}"
)
chain3 = LLMChain(llm=llm, prompt=prompt3, output_key="article")

# CHAÎNE SÉQUENTIELLE
overall_chain = SequentialChain(
    chains=[chain1, chain2, chain3],
    input_variables=["topic"],
    output_variables=["article"],
    verbose=True
)

# EXÉCUTION
result = overall_chain({"topic": "AI pour PME"})
print(result["article"])
```

### 📊 Matrice : Types de Chains

| Type | Complexité | Cas d'Usage | Exemple |
|------|-----------|-----------|---------|
| **LLMChain** | ⭐ | Single prompt loop | Résumé |
| **SequentialChain** | ⭐⭐⭐ | Multi-step workflow | Brainstorm→Structure→Write |
| **TransformChain** | ⭐⭐ | Transformation données | JSON→Markdown |
| **RouterChain** | ⭐⭐⭐⭐ | Conditional routing | Classification→Prompt spécifique |
| **MultiRetrievalChain** | ⭐⭐⭐⭐ | Multi-source | RAG multiple documents |

---

## 5.3 — Agents Autonomes et ReAct Pattern

### 🧠 Qu'est-ce qu'un Agent ?

```
PROMPT SIMPLE:
Input → [LLM] → Output
        (stateless, pas d'action)


AGENT AUTONOME:
Input → [LLM] → Decision: Action? Query? Answer?
                    ↓
                IF Action → [Tool] → Observation
                           ↓
                    [LLM] → New decision
                           ↓ (loop jusqu'à Answer)
                Output

= Un système qui PENSE, AGIT, OBSERVE, puis ré-évalue
```

### 📋 ReAct Pattern (Reasoning + Acting)

```
┌─────────────────────────────────────────────────┐
│              ReAct LOOP (THINK → ACT → OBSERVE) │
├─────────────────────────────────────────────────┤
│                                                 │
│  STEP 1: THINK                                  │
│  ├─ Analyse le problème                        │
│  ├─ Détermine l'action nécessaire              │
│  └─ Output: Action plan                        │
│      ↓                                          │
│  STEP 2: ACT                                    │
│  ├─ Exécute l'action (outil, API, etc)        │
│  ├─ Capture le résultat                        │
│  └─ Output: Observation                        │
│      ↓                                          │
│  STEP 3: OBSERVE                                │
│  ├─ Intègre l'observation                      │
│  ├─ Re-évalue le plan                          │
│  └─ Décide: Next action ou Answer?             │
│                                                 │
│  LOOP jusqu'à satisfait ✓                      │
│                                                 │
└─────────────────────────────────────────────────┘
```

### 💡 Exemple : Agent Répondant à des Questions

#### Scenario: "Quel est le PIB de la France en 2024?"

```
ITERATION 1 - THINK:
Agent: "J'ai besoin de chercher des données économiques récentes"

ACTION:
Agent utilise: SearchTool("France GDP 2024")
Observation: "France GDP 2024: €3.0 trillion (estimé)"

OBSERVE:
Agent: "J'ai trouvé une réponse. Elle est à jour et complète ✓"
Answer: "Le PIB de la France en 2024 est environ €3.0 trillion"

---

ITERATION 2 - THINK (si pas satisfait):
Agent: "Je veux vérifier avec une source officielle"

ACTION:
Agent utilise: APITool(INSEE)  // Institut national stats
Observation: "INSEE confirms €2.95-3.05 trillion range"

OBSERVE:
Agent: "Maintenant j'ai une source fiable ✓"
Answer: "Selon l'INSEE, le PIB 2024 est ≈ €3.0 trillion"
```

### 🛠️ Outils Disponibles pour Agents

```
┌─────────────────────────────────────────────────┐
│          TYPES D'OUTILS POUR AGENTS             │
├─────────────────────────────────────────────────┤
│                                                 │
│  1. INFORMATION RETRIEVAL                       │
│  ├─ Search (Google, Bing)                      │
│  ├─ Wikipedia API                              │
│  └─ Custom knowledge base                      │
│                                                 │
│  2. COMPUTATION                                 │
│  ├─ Calculator                                 │
│  ├─ Code executor (Python)                     │
│  └─ SQL executor                               │
│                                                 │
│  3. EXTERNAL APIS                               │
│  ├─ Weather API                                │
│  ├─ Financial APIs                             │
│  └─ Custom endpoints                           │
│                                                 │
│  4. MEMORY TOOLS                                │
│  ├─ Document retrieval (RAG)                   │
│  ├─ Long-term memory                           │
│  └─ Context management                         │
│                                                 │
│  5. ACTION TOOLS                                │
│  ├─ Email sender                               │
│  ├─ File writer                                │
│  └─ API caller                                 │
│                                                 │
└─────────────────────────────────────────────────┘
```

---

## 5.4 — Memory Management et Contexte Persistant

### 🧠 Types de Mémoire

```
┌──────────────────────────────────────────────────────┐
│             HIÉRARCHIE DE MÉMOIRE                    │
├──────────────────────────────────────────────────────┤
│                                                      │
│  SHORT-TERM (Session Memory)                        │
│  ├─ Durée: Minutes (1 session)                      │
│  ├─ Contenu: Conversation courante                  │
│  ├─ Accès: Rapide                                   │
│  └─ Usecase: ChatBot, Q&A                          │
│                                                      │
│  MID-TERM (Context Accumulation)                    │
│  ├─ Durée: Heures (1 journée)                      │
│  ├─ Contenu: Décisions prises, apprentissages       │
│  ├─ Accès: Modéré                                   │
│  └─ Usecase: Projet multi-étapes                   │
│                                                      │
│  LONG-TERM (Persistent Storage)                     │
│  ├─ Durée: Mois/Années                             │
│  ├─ Contenu: Connaissances, patterns, habits       │
│  ├─ Accès: Lent (rétrieved via search)             │
│  └─ Usecase: Knowledge base, RAG                   │
│                                                      │
└──────────────────────────────────────────────────────┘
```

### 💾 Implémentation: Memory Buffer

```python
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain

memory = ConversationBufferMemory()

# TURN 1
memory.save_context(
    {"input": "Salut, je suis un entrepreneur"},
    {"output": "Enchanté! Que puis-je faire pour vous?"}
)

# TURN 2 (memory incluse automatiquement)
memory.save_context(
    {"input": "Je veux lancer une startup IA"},
    {"output": "Excellent! Racontez-moi votre vision..."}
)

# Retrieval
print(memory.buffer)
# Output: "Human: Salut... AI: Enchanté!... Human: Je veux lancer..."
```

### 📊 Formule d'Efficacité Mémoire

```
Efficacité_Contexte = Relevance + Completeness + Coherence

Sans mémoire:
  Relevance: 0.4 (pas de context antérieur)
  Completeness: 0.3 (pas d'historique)
  Coherence: 0.5 (pas de continuité)
  = 1.2 (baseline)

Avec mémoire (5 turns):
  Relevance: 0.95 (contexte complet)
  Completeness: 0.90 (historique riche)
  Coherence: 0.95 (continuité)
  = 2.8

GAIN: 2.8 / 1.2 = 2.33x! ✓

Avec mémoire (20 turns):
  = 3.8 (rendement décroissant observable)
```

---

## 5.5 — Production Workflows : Cas Complet

### 🏭 Scenario: Système de Génération de Stratégie Marketing

#### Architecture Complète

```
USER INPUT: "Je lance une startup SaaS B2B"
    ↓
AGENT STAGE 1: RESEARCH (Memory: Vide)
    ├─ Tool: SearchTool("B2B SaaS market trends 2025")
    ├─ Tool: APITool(Competition Intel)
    └─ Observation: Market data collected
        ↓ (Memory: Market context saved)
    ↓
AGENT STAGE 2: ANALYSIS (Memory: Market context)
    ├─ Prompt: Analyse le marché avec context
    ├─ Output: TAM, segments, competitors
    └─ Memory: Analysis saved
        ↓
AGENT STAGE 3: STRATEGY (Memory: Market + Analysis)
    ├─ Sequential Chain:
    │  ├─ Prompt 1: Positioning
    │  ├─ Prompt 2: Go-to-market
    │  └─ Prompt 3: Financial projections
    └─ Memory: Strategy saved
        ↓
AGENT STAGE 4: VALIDATION (Memory: Full context)
    ├─ Self-critique: Review strategy
    ├─ Tool: ComplianceCheck
    └─ Output: Refined strategy
        ↓
FINAL OUTPUT: Complete 30-page strategy document
WITH Memory trail for audit/iteration
```

---

## 🎯 Exercices Progressifs

### ✏️ Exercice 1: Chaîne Séquentielle Basique (Facile, 20 min)

**Objectif:** Créer une 3-prompt chain pour résumer un article

**Étape 1:** Définir les 3 prompts
```
Prompt 1: "Identifie les 5 points clés"
Prompt 2: "Organise en structure: Intro + Points + Conclu"
Prompt 3: "Écris un résumé de 200 mots"
```

**Étape 2:** Implémenter en LangChain (pseudo-code)
```python
chain1 = LLMChain(llm=llm, prompt=prompt1)
chain2 = LLMChain(llm=llm, prompt=prompt2)
chain3 = LLMChain(llm=llm, prompt=prompt3)
overall = SequentialChain([chain1, chain2, chain3])
```

**Étape 3:** Tester et comparer avec single-prompt
```
Single prompt quality: 60%
3-chain quality: 85% (+42% improvement)
```

---

### ✏️ Exercice 2: Branching Chain Conditionnelle (Moyen, 30 min)

**Objectif:** Créer un agent qui route vers le bon prompt

**Scenario:** Classification d'email → Réponse personnalisée

```
INPUT: Customer email
    ↓
PROMPT 1: Classify (Support / Sales / Complaint)
    ↓
IF Support → PROMPT 2A: Technical help
IF Sales → PROMPT 2B: Product pitch
IF Complaint → PROMPT 2C: Resolution offer
    ↓
OUTPUT: Personalized response
```

**Test:**
```
Chaîne linéaire: 70% appropriation (réponses génériques)
Branching chain: 92% appropriation (réponses ciblées)
GAIN: +31% 🎯
```

---

### ✏️ Exercice 3: Agent Autonome avec Tools (Avancé, 45 min)

**Objectif:** Construire un agent répondant à des questions complexes

**Tools disponibles:**
- SearchTool (Google)
- CalculatorTool
- PythonREPL
- WebScraperTool

**Question difficile:** "Quel sera le ROI d'une campagne marketing de €50K pour une startup SaaS avec CAC=€500?"

**Boucle ReAct attendue:**
```
THINK: "Besoin de données: taille marché, conversion rates"
ACT: SearchTool("SaaS marketing benchmarks 2025")
OBSERVE: "Conversion rate ~3% pour segment B2B"

THINK: "Peux maintenant calculer"
ACT: CalculatorTool("50000 / 500 = 100 customers")
OBSERVE: "100 customers acquis"

THINK: "Besoin LTV pour ROI complet"
ACT: SearchTool("SaaS LTV typical models")
OBSERVE: "LTV/CAC ratio idéal = 3:1"

THINK: "Calcul final"
ACT: CalculatorTool("100 * (500*3) = 150000 revenue")
OBSERVE: "Revenue = €150K = ROI 200%"

ANSWER: "ROI estimé: ~200% (€150K revenue sur €50K invest)"
```

---

## 📊 Synthèse du Chapitre

| Concept | Leçon Clé | Impact | Application |
|---------|-----------|--------|-------------|
| **Sequential Chain** | Décomposer tâches complexes | +2-3x qualité | Workflows linéaires |
| **Branching Chain** | Router intelligemment | +30% appropriation | Classification → Action |
| **Parallel Chain** | Diversifier perspectives | +20% richesse réponse | Voting/consensus |
| **ReAct Agents** | Penser → Agir → Observer | +4-5x résolution problèmes | Autonomous systems |
| **Memory Management** | Contexte persistant | +2x efficacité | Conversations longues |
| **Tool Integration** | Accès à ressources externes | Illimité | APIs, calcul, search |

---

## 🎯 Évaluation & Auto-Test

### ✓ Questions de Vérification

1. **Quelle est la différence entre Single Prompt et Chaîne?**
   - Réponse: Single = 1 action; Chaîne = workflows complexes multi-étapes

2. **Quelle architecture pour "Research → Analyze → Write"?**
   - Réponse: SequentialChain

3. **Comment fonctionne ReAct?**
   - Réponse: Boucle Think → Act → Observe jusqu'à solution

4. **Quel gain typique d'une 3-prompt chain?**
   - Réponse: +2-3x amélioration qualité vs single prompt

5. **Pourquoi la mémoire est critique?**
   - Réponse: Maintient contexte → cohérence → compréhension accumulée

---

## 📚 Références Croisées

**Liens vers d'autres chapitres:**
- → [Chapitre 3.6: Recursive Prompts](../Chapitre_3/Taxonomy_des_prompts.md#36--recursive-prompts-itération-et-chaîning)
- → [Chapitre 4: Contexte Persistent](../Chapitre_4/Conception_contexte_et_roles.md#45--cohérence-sur-longues-conversations)
- → [Chapitre 6: Few-shot Patterns](../Chapitre_6/Few_shot_Zero_shot_Meta_prompting.md) (à venir)
- → [Templates: Agents](../../05_Annexes/Templates_prompts_reutilisables.md#42--chain-of-thought-agent)
- → [Glossaire: LangChain, ReAct](../../05_Annexes/Glossaire_technique.md#l)
- → [Infographie #11: Lifecycle](../../Syntheses_Visuelles/Infographies.md#-lifecycle-du-prompt-engineering)

---

## 🚀 Prochain Chapitre

**Chapitre 6 - Few-shot / Zero-shot / Meta-prompting**

Maintenant que vous maîtrisez les chaînes et agents, apprenez à **optimiser chaque prompt individuellement** :
- Few-shot learning patterns
- Zero-shot reasoning
- Meta-prompting (prompts qui génèrent prompts)
- Prompt optimization automatique

**À bientôt! 👋**
