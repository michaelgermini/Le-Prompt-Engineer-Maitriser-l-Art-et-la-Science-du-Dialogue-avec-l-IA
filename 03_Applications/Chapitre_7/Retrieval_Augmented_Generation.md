# 📖 Chapitre 7 : RAG (Retrieval-Augmented Generation)

**Pages : 30 | Durée d'étude : 4-5 heures | Niveau : Avancé+**

## 🎯 Objectifs du Chapitre

À la fin de ce chapitre, vous saurez :

- [ ] Architec turer un système RAG complet
- [ ] Intégrer embeddings et vector databases
- [ ] Implémenter la recherche hybride (dense + sparse)
- [ ] Optimiser la pertinence des résultats
- [ ] Déployer en production avec indexation et caching

---

## 7.1 — Architecture RAG : Le Concept Révolutionnaire

### 📊 Paradigme : Prompting vs RAG

```
PARADIGME 1 - PROMPTING SEUL (Knowledge in LLM):
User Query → [LLM with training data] → Answer ❌ Limité à:
                                          - Knowledge cut-off
                                          - Pas de données temps réel
                                          - Hallucinations possibles

PARADIGME 2 - RAG (External Knowledge):
User Query → [Retriever] → Relevant Documents
    ↓
    [Documents + Query] → [LLM] → Answer ✅ Bénéfices:
                                  - Données à jour
                                  - Explicitabilité (citations)
                                  - Moins d'hallucinations
                                  - Domaines spécifiques
```

### 🏗️ Stack Complet RAG

```
┌──────────────────────────────────────────────────────────┐
│                  RAG ARCHITECTURE STACK                  │
├──────────────────────────────────────────────────────────┤
│                                                          │
│  LAYER 1: DATA SOURCES                                  │
│  ├─ Documents (PDFs, HTML, Markdown)                    │
│  ├─ Databases (SQL, NoSQL)                              │
│  ├─ APIs (Real-time data)                               │
│  └─ Web (Web scraping)                                  │
│        ↓ [Chunking & Preprocessing]                     │
│                                                          │
│  LAYER 2: EMBEDDINGS                                    │
│  ├─ Encoding: Text → Vector (768-1536 dims)            │
│  ├─ Models: OpenAI, Cohere, open-source                │
│  └─ Storage: Vector DB index                            │
│        ↓ [Indexing]                                     │
│                                                          │
│  LAYER 3: VECTOR DATABASE                              │
│  ├─ Pinecone, Weaviate, Milvus, Qdrant                │
│  ├─ Similarity search (cosine, L2)                      │
│  └─ Metadata filtering                                   │
│        ↓ [Retrieval at query time]                      │
│                                                          │
│  LAYER 4: RETRIEVER + RANKING                          │
│  ├─ Dense retrieval (semantic)                          │
│  ├─ Sparse retrieval (BM25, keywords)                   │
│  ├─ Hybrid fusion                                       │
│  └─ Reranking (ColBERT, etc)                           │
│        ↓ [Top-K documents selected]                     │
│                                                          │
│  LAYER 5: LLM GENERATION                               │
│  ├─ Context assembly                                    │
│  ├─ Augmented prompt: [Docs + Query]                   │
│  └─ Generation with citations                           │
│        ↓                                                │
│  OUTPUT: Answer with references                        │
│                                                          │
└──────────────────────────────────────────────────────────┘
```

### 💡 Exemple Concret : Question Technique

#### ❌ Prompting Seul (60% efficacité)
```
Query: "Quel est le nouveau pricing de l'API OpenAI en 2025?"

Sans RAG:
- LLM réfère à données d'entraînement (2024)
- Knowledge cut-off: Mai 2024
- Réponse: Outdated pricing ❌
- Confiabilité: Basse (hallucination risque)
```

#### ✅ RAG System (95% efficacité)
```
Query: "Quel est le nouveau pricing de l'API OpenAI en 2025?"

Avec RAG:
1. Retriever: Cherche "OpenAI pricing 2025" dans docs
2. Finds: [Latest pricing page, API docs, blog post]
3. Augmented Prompt: 
   "Based on: [documents récents], réponds..."
4. LLM: Génère réponse avec contexte à jour
5. Output: Pricing exact + citations ✓

Confiabilité: Haute (données time-bound)
```

### 📈 Formule d'Impact RAG

```
Qualité_RAG = Retrievability × Relevance × Generation × Sources

EXEMPLE 1 - Mauvais RAG:
  Retrievability: 0.6 (beaucoup de docs perdus)
  Relevance: 0.5 (ranking faible)
  Generation: 0.7 (LLM confusion)
  Sources: 0.3 (pas de citations)
  = 0.6 × 0.5 × 0.7 × 0.3 = 0.063 (FAIBLE)

EXEMPLE 2 - Excellent RAG:
  Retrievability: 0.95 (indexing parfait)
  Relevance: 0.93 (ranking optimisé)
  Generation: 0.92 (contexte clair)
  Sources: 0.95 (citations précises)
  = 0.95 × 0.93 × 0.92 × 0.95 = 0.767 (EXCELLENT)

GAIN: 0.767 / 0.063 = 12.2x amélioration! 🚀
```

---

## 7.2 — Embeddings et Vector Databases

### 🧠 Embeddings : Texte → Vecteurs

```
CONCEPT:
"Le chat dort" → [0.23, -0.18, 0.91, ..., 0.02] (768 dimensions)
"The cat sleeps" → [0.22, -0.19, 0.90, ..., 0.03] (très proche!)

Les embeddings capturent le SENS:
├─ Mots similaires → Vecteurs proches
├─ Antonymes → Vecteurs éloignés
└─ Relations → Géométrie vectorielle
```

### 📊 Modèles d'Embeddings Courants

| Modèle | Dimensions | Cas d'Usage | Vitesse |
|--------|-----------|-----------|---------|
| **text-embedding-3-small** | 1536 | Production générale | Rapide |
| **text-embedding-3-large** | 3072 | Haute précision | Modéré |
| **all-MiniLM-L6-v2** | 384 | Open-source, léger | Très rapide |
| **bge-large-en-v1.5** | 1024 | Ranking, MTEB top | Rapide |
| **voyage-large-2** | 1024 | Production spécialisée | Modéré |

### 💻 Code : Embedding et Indexing

```python
import numpy as np
from openai import OpenAI
import pinecone

# ÉTAPE 1: Créer embeddings
client = OpenAI(api_key="...")

documents = [
    "ChatGPT est un modèle de langage par OpenAI",
    "Claude est développé par Anthropic",
    "Llama est un modèle open-source de Meta"
]

# Générer embeddings
embeddings = []
for doc in documents:
    response = client.embeddings.create(
        input=doc,
        model="text-embedding-3-small"
    )
    embedding = response.data[0].embedding
    embeddings.append(embedding)

# ÉTAPE 2: Indexer dans Pinecone
pc = pinecone.Pinecone(api_key="...")
index = pc.Index("document-index")

vectors_to_upsert = [
    (f"doc_{i}", emb, {"text": documents[i]})
    for i, emb in enumerate(embeddings)
]

index.upsert(vectors=vectors_to_upsert)

# ÉTAPE 3: Retrieval à query time
query = "Quel est le modèle d'OpenAI?"
query_emb = client.embeddings.create(
    input=query,
    model="text-embedding-3-small"
).data[0].embedding

results = index.query(
    vector=query_emb,
    top_k=3,
    include_metadata=True
)

# Résultats: Les 3 documents les plus pertinents
for match in results["matches"]:
    print(f"Score: {match['score']:.2f} - {match['metadata']['text']}")
```

### 📋 Étapes RAG Indexing

```
PHASE 1: INGESTION (Une fois)
├─ Collecter documents
├─ Chunking (division en segments)
├─ Métadonnées (source, date, etc)
└─ Stockage temporaire

PHASE 2: EMBEDDING (Once per doc)
├─ Pour chaque chunk:
│  ├─ Encoder en vecteur
│  ├─ Ajouter métadonnées
│  └─ Upserter en DB
└─ Build indexes

PHASE 3: QUERY (At runtime)
├─ Recevoir query utilisateur
├─ Encoder query en vecteur
├─ Search dans vector DB
├─ Rerank résultats
└─ Assemble context

PHASE 4: GENERATION
├─ Augment prompt with docs
├─ LLM génère réponse
├─ Ajouter citations
└─ Return final answer
```

---

## 7.3 — Retrieval Strategies : Dense vs Sparse vs Hybrid

### 🔍 Stratégie 1: Dense Retrieval (Semantic)

```
CONCEPT: Similarité sémantique via vecteurs

Query: "Comment déployer un LLM?"
       → Embedding: [0.12, 0.45, ...]

Documents:
- "Deployment strategies for LLMs" → Score: 0.92 ✓
- "Training LLMs from scratch" → Score: 0.45 ✗
- "Fine-tuning techniques" → Score: 0.38 ✗

Resultat: Top 1 = Doc 1 (très pertinent!)

Avantages:
✓ Comprend le sens
✓ Travaille avec paraphrases
✓ Capture relations sémantiques

Désavantages:
✗ Coûteux en compute (embeddings)
✗ Peut miss keywords spécifiques
✗ Nécessite vecteur databases
```

### 🔍 Stratégie 2: Sparse Retrieval (Keyword-Based)

```
CONCEPT: BM25, TF-IDF, matching exact keywords

Query: "deployment LLM"
       → Keywords: {deployment, LLM}

Documents:
- "Deployment strategies for LLMs" 
  → Contains all keywords → Score: 1.0 ✓
- "Training LLMs from scratch"
  → Contains only "LLMs" → Score: 0.5 ✗
- "How to deploy models"
  → Contains "deployment" → Score: 0.5 ✗

Result: Top 1 = Doc 1 (exact match!)

Avantages:
✓ Rapide et léger
✓ Explicitabilité (keywords)
✓ Pas de embeddings nécessaires
✓ Exact matching

Désavantages:
✗ Pas de compréhension sémantique
✗ Sensible aux formulations
✗ Miss synonymes et paraphrases
```

### 🔍 Stratégie 3: Hybrid Retrieval (Best of Both)

```
ARCHITECTURE:

Query → [Dense Retrieval]    [Sparse Retrieval]
        ↓                      ↓
    Top-K dense results    Top-K sparse results
        ↓                      ↓
        └─→ [Fusion & Ranking] ←─┘
            (RRF or weighted)
            ↓
        Final Top-K (Best of both)

EXAMPLE:
Query: "Deploy LLM to production"

Dense: Returns [semantic-relevant docs]
  - "Cloud deployment best practices"
  - "LLM production checklist"
  - "Container orchestration"

Sparse: Returns [keyword-exact docs]
  - "Deploy LLM production"
  - "LLM deployment tools"
  - "Production deployment guide"

Hybrid (Union): Returns [combined + ranked]
  - "Deploy LLM production" ← Excellent! (both methods)
  - "LLM production checklist" ← Good (dense)
  - "Production deployment guide" ← Good (sparse)

GAIN: ~15-20% vs best single method
```

### 💻 Code : Hybrid Retrieval

```python
from rank_bm25 import BM25Okapi
from openai import OpenAI

class HybridRetriever:
    def __init__(self, documents, vector_db):
        self.documents = documents
        self.vector_db = vector_db
        
        # BM25 indexing
        tokenized_docs = [doc.split() for doc in documents]
        self.bm25 = BM25Okapi(tokenized_docs)
        
        self.client = OpenAI()
    
    def dense_retrieval(self, query: str, k: int = 5):
        """Semantic search via embeddings"""
        query_emb = self.client.embeddings.create(
            input=query,
            model="text-embedding-3-small"
        ).data[0].embedding
        
        results = self.vector_db.query(
            vector=query_emb,
            top_k=k
        )
        return results
    
    def sparse_retrieval(self, query: str, k: int = 5):
        """Keyword matching via BM25"""
        scores = self.bm25.get_scores(query.split())
        top_indices = np.argsort(scores)[-k:][::-1]
        return [
            {"id": i, "score": scores[i]}
            for i in top_indices
        ]
    
    def hybrid_search(self, query: str, k: int = 5):
        """Combine both methods"""
        dense_results = self.dense_retrieval(query, k)
        sparse_results = self.sparse_retrieval(query, k)
        
        # RRF (Reciprocal Rank Fusion)
        combined_scores = {}
        
        for i, result in enumerate(dense_results):
            doc_id = result["id"]
            combined_scores[doc_id] = (
                combined_scores.get(doc_id, 0) + 1/(i+60)
            )
        
        for i, result in enumerate(sparse_results):
            doc_id = result["id"]
            combined_scores[doc_id] = (
                combined_scores.get(doc_id, 0) + 1/(i+60)
            )
        
        # Sort by combined score
        ranked = sorted(
            combined_scores.items(),
            key=lambda x: x[1],
            reverse=True
        )[:k]
        
        return ranked
```

---

## 7.4 — Production RAG : Optimisation et Scaling

### 📊 Cycle d'Optimisation RAG

```
PROBLÈME IDENTIFIÉ:
├─ Low retrieval rate
├─ Low relevance
├─ Hallucinations in generation
└─ Slow query times

DIAGNOSTIC:

1. CHUNK SIZE TUNING:
   ├─ Trop petit: Context fragmenté
   ├─ Trop gros: Bruit
   └─ Optimal: 256-512 tokens

2. RETRIEVAL METRICS:
   ├─ Hit Rate: % queries trouvent réponse
   ├─ Mean Reciprocal Rank: Position de doc correct
   └─ Normalized DCG: Ranking quality

3. GENERATION QUALITY:
   ├─ Faithfulness: Répond aux docs?
   ├─ Relevance: Pertinent pour query?
   └─ Citation accuracy: Sources justes?

INTERVENTIONS:

✓ Améliorer embeddings
✓ Optimiser chunking strategy
✓ Ajouter reranking
✓ Hybrid retrieval
✓ Caching des queries fréquentes
✓ A/B test prompt changes
```

### 🚀 Optimisations Courantes

```
┌────────────────────────────────────────────────────┐
│        PERFORMANCE OPTIMIZATION MATRIX              │
├────────────────────────────────────────────────────┤
│                                                    │
│ 1. INDEXING OPTIMIZATION                          │
│ ├─ Chunking strategy (overlap, size)              │
│ ├─ Metadata enrichment                            │
│ └─ Prefix caching for vectors                     │
│    Impact: +10-15% recall                         │
│                                                    │
│ 2. RETRIEVAL OPTIMIZATION                         │
│ ├─ Reranking (ColBERT, etc)                       │
│ ├─ Hybrid search + fusion                         │
│ └─ Query expansion/decomposition                  │
│    Impact: +20-30% precision                      │
│                                                    │
│ 3. GENERATION OPTIMIZATION                        │
│ ├─ Better system prompts                          │
│ ├─ Guided generation with citations               │
│ └─ Temperature tuning (0.1 for facts)             │
│    Impact: +15-20% answer quality                 │
│                                                    │
│ 4. CACHING STRATEGIES                             │
│ ├─ Query caching (exact matches)                  │
│ ├─ Embedding caching                              │
│ └─ Generated answer caching                       │
│    Impact: -80% latency for hot queries           │
│                                                    │
│ 5. SCALING INFRASTRUCTURE                         │
│ ├─ Distributed vector DB                          │
│ ├─ GPU acceleration for embeddings                │
│ └─ Load balancing                                 │
│    Impact: 10-100x throughput                     │
│                                                    │
└────────────────────────────────────────────────────┘
```

---

## 🎯 Exercices Progressifs

### ✏️ Exercice 1: RAG Basique (Facile, 25 min)

**Objectif:** Implémenter un simple RAG système

**Étape 1:** Préparer documents
```
Documents:
- "Machine learning est l'étude des algorithmes..."
- "Deep learning utilise les réseaux de neurones..."
- "NLP traite le traitement du langage naturel..."
```

**Étape 2:** Créer embeddings
```python
from openai import OpenAI

client = OpenAI()
for doc in documents:
    embedding = client.embeddings.create(
        input=doc,
        model="text-embedding-3-small"
    ).data[0].embedding
    print(f"Doc: {len(embedding)} dimensions")
```

**Étape 3:** Tester retrieval
```
Query: "Comment les réseaux de neurones fonctionnent?"
Retrieved: "Deep learning utilise les réseaux..."
Quality: ✓ Pertinent
```

---

### ✏️ Exercice 2: Hybrid Retrieval (Moyen, 35 min)

**Objectif:** Comparer Dense vs Sparse vs Hybrid

**Setup:**
```
5 documents sur AI/ML
3 queries de test
Mesure: Precision@3 (top 3 pertinents?)
```

**Results:**
```
Query: "Deployment of LLM models"

Dense only: 2/3 pertinents = 66%
Sparse only: 1/3 pertinents = 33%
Hybrid: 3/3 pertinents = 100% ✓

GAIN hybrid: +50% précision!
```

---

### ✏️ Exercice 3: Production RAG Pipeline (Avancé, 50 min)

**Objectif:** Build end-to-end RAG avec optimisation

**Pipeline:**
```
1. Data ingestion (PDFs → text)
2. Chunking (size=512, overlap=50)
3. Embeddings (batch processing)
4. Vector DB indexing
5. Hybrid retrieval with reranking
6. LLM generation with citations
7. Caching layer
8. Metrics & monitoring
```

**Metrics à mesurer:**
```
- Indexing time: < 5min (100 docs)
- Query latency: < 1s (cached)
- Retrieval recall: > 90%
- Answer accuracy: > 85%
```

---

## 📊 Synthèse du Chapitre

| Composant | Rôle | Impact | Optimisation |
|-----------|------|--------|--------------|
| **Embeddings** | Représenter texte | Sémantique capture | Modèle + qualité docs |
| **Vector DB** | Indexer & retriever | Speed/scale | Indexing strategy |
| **Dense Search** | Semantic | +20% recall | Hybrid + rerank |
| **Sparse Search** | Keywords exact | +15% precision | Query expansion |
| **Reranking** | Final ranking | +10% quality | ColBERT/cross-encoder |
| **Caching** | Latency | -80% hot queries | TTL policies |

---

## 🎯 Évaluation & Auto-Test

### ✓ Questions de Vérification

1. **Qu'est-ce que RAG fait que LLM seul ne peut pas?**
   - Réponse: Ajoute données actuelles, explicitabilité, moins d'hallucinations

2. **Différence embeddings dense vs sparse?**
   - Réponse: Dense=sémantique; Sparse=keywords

3. **Quand utiliser hybrid retrieval?**
   - Réponse: Quand besoin de sémantique ET keywords exactes

4. **Impact optimal chunking?**
   - Réponse: 256-512 tokens avec overlap 50-100

5. **Comment mesurer RAG quality?**
   - Réponse: Retrieval recall, ranking DCG, generation faithfulness

---

## 📚 Références Croisées

**Liens vers d'autres chapitres:**
- → [Chapitre 5: Chains & Agents](../Chapitre_5/Prompt_chaining_et_agents.md#54--memory-management)
- → [Chapitre 6: Few-shot patterns](../Chapitre_6/Few_shot_Zero_shot_Meta_prompting.md)
- → [Chapitre 8: Production Scaling](../Chapitre_8/Production_et_Scaling.md) (à venir)
- → [Templates: RAG Patterns](../../05_Annexes/Templates_prompts_reutilisables.md#31--retrieval-augmented-generation)
- → [Glossaire: Embeddings, Vector DB](../../05_Annexes/Glossaire_technique.md#e)

---

## 🚀 Prochain Chapitre

**Chapitre 8 - Production & Scaling**

Déployez vos systèmes RAG/PE en production :
- Monitoring & observability
- Cost optimization
- Latency reduction
- A/B testing & experimentation

**À bientôt! 👋**
