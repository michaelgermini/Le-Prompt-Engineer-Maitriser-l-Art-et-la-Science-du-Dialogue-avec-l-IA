# 📖 Chapitre 8 : Production & Scaling

**Pages : 25 | Durée d'étude : 3-4 heures | Niveau : Expert**

## 🎯 Objectifs du Chapitre

À la fin de ce chapitre, vous saurez :

- [ ] Monitorer et mesurer les systèmes de prompting
- [ ] Optimiser les coûts (tokens, latency, infrastructure)
- [ ] Implémenter A/B testing pour les prompts
- [ ] Scaler en production (throughput, reliability)
- [ ] Orchestrer avec LangSmith, Prompt Flow, etc.

---

## 8.1 — Observability et Monitoring

### 📊 Les 4 Piliers de l'Observability

```
┌──────────────────────────────────────────────────────┐
│        OBSERVABILITY FRAMEWORK (4 PILLARS)           │
├──────────────────────────────────────────────────────┤
│                                                      │
│  PILIER 1: METRICS                                  │
│  ├─ Latency: 95th percentile < 2s                   │
│  ├─ Throughput: Queries/sec                         │
│  ├─ Cost: $/query or $/day                          │
│  ├─ Quality: Accuracy, relevance, hallucination %   │
│  └─ Alertes: > thresholds → PagerDuty              │
│                                                      │
│  PILIER 2: TRACES                                   │
│  ├─ Request flow: Input → Retrieval → Generation   │
│  ├─ Token counts: Prompt tokens, completion tokens │
│  ├─ API calls: Timing for each external call       │
│  └─ Error stack: Where failures occur              │
│                                                      │
│  PILIER 3: LOGS                                     │
│  ├─ Debug logs: Detailed execution flow            │
│  ├─ Error logs: Exceptions + context               │
│  ├─ Query logs: User queries for analysis          │
│  └─ Performance logs: Slow query identification    │
│                                                      │
│  PILIER 4: USER FEEDBACK                            │
│  ├─ Thumbs up/down on answers                      │
│  ├─ Manual corrections                              │
│  ├─ User satisfaction surveys                      │
│  └─ Business metrics: Conversion, churn            │
│                                                      │
└──────────────────────────────────────────────────────┘
```

### 💻 Code : Monitoring avec LangSmith

```python
from langsmith import Client, traceable
import logging

# Initialize LangSmith
client = Client(api_key="...")

# Define traceable function
@traceable(name="rag_query", client=client)
def rag_query(query: str, documents: list) -> dict:
    """RAG pipeline with automatic tracing"""
    
    # STAGE 1: Retrieval
    retrieved = retrieve_documents(query, documents)
    
    # STAGE 2: Ranking
    ranked = rank_documents(retrieved, query)
    
    # STAGE 3: Generation
    answer = generate_answer(query, ranked)
    
    return {
        "query": query,
        "answer": answer,
        "sources": ranked,
        "tokens_used": get_token_count(answer)
    }

# Automatic metrics collection:
# - Latency (per stage)
# - Token counts
# - API calls
# - Success/failure
# - User feedback integration

# Usage with feedback
result = rag_query("What is RAG?", my_documents)
client.create_feedback(
    run_id=result.run_id,
    key="user_satisfaction",
    score=1.0,  # 1=good, 0=bad
    comment="Answer was accurate and relevant"
)
```

### 📈 Formule d'Health Score Système

```
System_Health = (Availability × Accuracy × Speed × Cost_Efficiency)^0.25

EXEMPLE 1 - Système Dégradé:
  Availability: 0.95 (95% uptime)
  Accuracy: 0.78 (78% correct answers)
  Speed: 0.60 (P95 latency = 5s)
  Cost: 0.50 (Too expensive per query)
  = (0.95 × 0.78 × 0.60 × 0.50)^0.25 = 0.726 → YELLOW ALERT ⚠️

EXEMPLE 2 - Système Sain:
  Availability: 0.999 (99.9% SLA)
  Accuracy: 0.95 (95% correct)
  Speed: 0.95 (P95 < 500ms)
  Cost: 0.90 (Optimisé)
  = (0.999 × 0.95 × 0.95 × 0.90)^0.25 = 0.960 → GREEN ✓

INSIGHT: Cherchez équilibre, pas perfection sur tous axes
```

---

## 8.2 — Cost Optimization Strategies

### 💰 Anatomy of Cost

```
Cost_Total = (Prompt_Tokens × Rate_Prompt) + (Completion_Tokens × Rate_Completion)
           + Infrastructure_Cost + Data_Cost

EXEMPLE - RAG Query (GPT-4):
1. Embedding query: 10 tokens × $0.00002/token = $0.0002
2. Retrieval ranking: 500 tokens × $0.03/1K = $0.015
3. LLM generation:
   - Prompt: 2000 tokens × $0.03/1K = $0.06
   - Completion: 500 tokens × $0.06/1K = $0.03
4. Infrastructure: ~$0.01 (amortized)
   ────────────────────────────────
   TOTAL: ~$0.115 per query

Avec 1M queries/day:
Monthly cost: 30 × 1M × $0.115 = $3.45M ❌ OUCH!
```

### 🎯 5 Stratégies d'Optimisation Coûts

#### Stratégie 1: Caching & Deduplication
```
Problem: 30% des queries identiques répétées

Solution: 
├─ Exact match cache (Redis)
├─ Semantic cache (vector similarity)
└─ TTL: 1 hour - 7 days

Impact:
├─ Cache hit rate: 30-40%
├─ Cost reduction: -30-40%
└─ Latency: -1000ms (cache >> API)

Implementation:
```python
from redis import Redis

redis_client = Redis()

def cached_rag_query(query: str):
    # Check exact cache
    cache_key = f"query:{hash(query)}"
    cached = redis_client.get(cache_key)
    if cached:
        return json.loads(cached)  # +40% cost savings
    
    # Check semantic cache
    query_emb = embed(query)
    similar = semantic_search(query_emb, threshold=0.95)
    if similar:
        return similar["answer"]  # +25% cost savings
    
    # Full pipeline
    result = rag_query(query)
    redis_client.setex(cache_key, 3600, json.dumps(result))
    return result
```

#### Stratégie 2: Model Routing (Cost-Aware)
```
Problème: Utiliser GPT-4 partout coûte cher

Solution: Router vers modèles appropriés

Query Classification:
├─ Simple (Q&A about docs): Claude 3.5 Haiku (-70% coût)
├─ Complex (multi-step reasoning): GPT-4
├─ Creative: Claude 3.5 Sonnet
└─ Routing decision: 100ms

Impact:
├─ Cost: -40-60% (moyenne sur mix queries)
├─ Quality: Invariant (même ou meilleur)
└─ Latency: Haiku +10% faster

Code:
```python
def smart_model_router(query: str, complexity: float):
    if complexity < 0.3:  # Simple
        return "claude-3.5-haiku"  # $0.80/1M prompt tokens
    elif complexity < 0.7:  # Medium
        return "gpt-4-turbo"  # $10/1M prompt tokens
    else:  # Complex
        return "gpt-4o"  # $5/1M prompt tokens
```

#### Stratégie 3: Prompt Compression
```
Problème: Contexte RAG = 2000 tokens

Solution: Compresser context sans perdre information

Techniques:
1. Query-aware summarization
   Input: [10 docs, 5000 tokens]
   Output: [2-3 docs, 500 tokens] (90% info retained)

2. Information extraction
   Keep: Key facts, data points
   Remove: Filler, repetition

3. Hierarchical prompting
   User query → Retrieve top-3 docs
   → Extract key facts (100 tokens)
   → Generate answer

Impact:
├─ Context tokens: -60-80%
├─ Cost: -50-60% (less input)
├─ Quality: -5% (minor, acceptable)
└─ Latency: -200ms (smaller context)
```

#### Stratégie 4: Batch Processing
```
Problème: API pricing favorise batch processing

Solution: Grouper queries non-urgent

Use cases:
├─ Email summaries: Batch q4h
├─ Document indexing: Batch daily
├─ Analytics reports: Batch weekly

Savings:
├─ Batch API: -50% vs real-time
├─ Volume discounts: -20-30%
└─ Infrastructure: -40% (off-peak)

Impact: -60-80% pour non-critical queries
```

#### Stratégie 5: Fine-tuning vs Prompting Trade-off
```
Comparison:

PROMPTING (Current):
├─ Per query: $0.10
├─ Monthly (1M q): $3,000
├─ Development: 0 (ready now)
└─ Flexibility: High

FINE-TUNING (Training cost once):
├─ Training: $500-5000 (1-time)
├─ Per query: $0.02 (5x cheaper!)
├─ Monthly (1M q): $600 + training
├─ Development: 4-8 weeks
└─ Flexibility: Lower

Break-even: 
  Queries needed = Training_Cost / (CPP_Prompt - CPP_FT)
                 = $2000 / ($0.10 - $0.02)
                 = 25M queries (8 months)

RECOMMENDATION:
- Small scale (<100K/month): Prompting
- Medium scale (1M-10M/month): Evaluate FT
- Large scale (>50M/month): Must FT
```

### 📊 Cost Matrix: Modèles vs Use Cases

| Model | Cost/1K prompt | Simple | Medium | Complex | Best For |
|-------|----------------|--------|---------|---------|----------|
| **Haiku** | $0.80 | ✓✓ | ✗ | ✗ | Simple facts |
| **GPT-4 Turbo** | $10 | ✓ | ✓✓ | ✗ | Most tasks |
| **Claude 3.5 S** | $3 | ✓✓ | ✓✓ | ✓ | Balanced |
| **Llama 3.1-70B** | $0.59 | ✓ | ✓ | ✓ | Open-source |

---

## 8.3 — Latency Optimization

### ⏱️ Latency Budget Analysis

```
TYPICAL RAG QUERY BREAKDOWN:

Network: 50ms (connection establishment)
  ↓
Embedding query: 150ms (API latency)
  ↓
Vector search: 50ms (DB query)
  ↓
Reranking: 200ms (Model inference)
  ↓
LLM generation: 1200ms (streaming completion)
  ↓
Assembly: 50ms (formatting response)
  ────────────────────
TOTAL: ~1700ms (P95)

TARGET: < 1000ms (user tolerance)
GAP: -700ms to close
```

### 🚀 5 Optimizations High-Impact

#### 1. Parallelization
```
BEFORE (Sequential):
1. Embed query: 150ms
2. Search vectors: 50ms
3. Rerank: 200ms
4. Generate: 1200ms
└─ Total: 1600ms

AFTER (Parallel):
├─ Parallel streams:
│  ├─ Dense search: 50ms
│  ├─ Sparse search: 30ms
│  └─ Async fetch metadata: 20ms
│  └─ All at 50ms total
│
└─ Sequential (must wait):
   ├─ Embed query: 150ms
   ├─ Combined search: 50ms
   ├─ Rerank: 200ms
   └─ Generate: 1200ms
   └─ Total: 1600ms → 1450ms

Impact: -150ms (-10%)
```

#### 2. Model Warming & Caching
```
Problem: Cold start = 500ms penalty

Solution:
├─ Keep model in memory (warm)
├─ Batch requests to GPU
└─ Attention KV cache

Impact:
├─ Cold → Warm: -500ms
├─ Batch (8x): -70% latency
└─ KV cache: -40% per request
```

#### 3. Streaming Generation
```
BEFORE (Buffered):
1. LLM generates full response: 1200ms
2. Send all at once to user
└─ User sees delay: 1200ms

AFTER (Streaming):
1. LLM starts generating: 50ms
2. Stream tokens to user as generated
3. First token: 50ms
4. Full response: 1200ms total
└─ User sees: 50ms (perceived latency!)

User Experience: 1200ms → 50ms (subjective!)
```

#### 4. Regional Deployment
```
BEFORE (Centralized):
User in Sydney → API in US
└─ Latency: 200ms network + 1000ms compute = 1200ms

AFTER (Regional):
User in Sydney → API in Sydney
└─ Latency: 10ms network + 1000ms compute = 1010ms

Impact: -200ms just by regional placement!
```

#### 5. Smarter Retrieval
```
BEFORE:
1. Get top-100 candidates: 80ms
2. Rerank all 100: 200ms
└─ Total: 280ms

AFTER (Cascade):
1. Get top-10 fast: 30ms
2. Rerank 10: 50ms
3. If score < 0.8, expand to 30: 100ms
└─ Total: 30-130ms (average: 70ms, -75%!)

Trade-off: Slight quality loss in edge cases
```

---

## 8.4 — A/B Testing & Experimentation Framework

### 📊 Experimental Design

```
A/B TEST STRUCTURE:

┌─────────────────────────────────────────────┐
│          EXPERIMENT FRAMEWORK               │
├─────────────────────────────────────────────┤
│                                             │
│  SETUP:                                     │
│  ├─ Hypothesis: "Changing X improves Y"    │
│  ├─ Control: Current system                │
│  ├─ Treatment: New system                  │
│  └─ Sample size: Calculated for significance
│                                             │
│  EXECUTION:                                 │
│  ├─ Random allocation: 50/50 split         │
│  ├─ Duration: Until significance reached   │
│  ├─ Monitoring: Metrics dashboard          │
│  └─ Early stopping: If severe regression   │
│                                             │
│  ANALYSIS:                                  │
│  ├─ Statistical test: T-test or Chi-square │
│  ├─ P-value: < 0.05 for significance       │
│  ├─ Effect size: % improvement             │
│  └─ Confidence interval: +/- bounds        │
│                                             │
│  DECISION:                                  │
│  ├─ Win: Deploy treatment                  │
│  ├─ Lose: Keep control                     │
│  └─ Inconclusive: Continue experiment      │
│                                             │
└─────────────────────────────────────────────┘
```

### 💡 Exemple : A/B Test de Prompt

#### Scenario: Améliorer la qualité des réponses

```
HYPOTHESIS: "Adding few-shot examples improves accuracy"

CONTROL (Prompt v1):
"Answer this question based on context: {query}"

TREATMENT (Prompt v2):
"Answer this question based on context:
EXAMPLE 1:
Q: "What is X?"
A: "X is..."
EXAMPLE 2:
Q: "What is Y?"
A: "Y is..."
Q: {query}
A:"

METRICS:
├─ Primary: Accuracy (% correct)
├─ Secondary: Latency, cost
└─ Sample size: 5000 queries per variant

RESULTS AFTER 1 WEEK:
Control:   82.3% accuracy (n=5000)
Treatment: 87.1% accuracy (n=5000)
Difference: +4.8% (p < 0.001, significant! ✓)
Cost delta: +8% (acceptable for +4.8% accuracy)

DECISION: Deploy treatment!
```

### 💻 Code : A/B Testing Framework

```python
from scipy.stats import chi2_contingency
import time
from dataclasses import dataclass

@dataclass
class ExperimentResult:
    control_metric: float
    treatment_metric: float
    p_value: float
    is_significant: bool

def run_ab_test(
    control_prompt: str,
    treatment_prompt: str,
    queries: list,
    metric_fn: callable,
    alpha: float = 0.05
) -> ExperimentResult:
    """Run A/B test and return statistical significance"""
    
    control_results = []
    treatment_results = []
    
    # Split queries 50/50
    control_queries = queries[:len(queries)//2]
    treatment_queries = queries[len(queries)//2:]
    
    # CONTROL: Current prompt
    for query in control_queries:
        response = llm(control_prompt, query)
        score = metric_fn(query, response)
        control_results.append(score)
    
    # TREATMENT: New prompt
    for query in treatment_queries:
        response = llm(treatment_prompt, query)
        score = metric_fn(query, response)
        treatment_results.append(score)
    
    # Statistical test
    control_mean = np.mean(control_results)
    treatment_mean = np.mean(treatment_results)
    
    # T-test for significance
    t_stat, p_value = scipy.stats.ttest_ind(
        control_results,
        treatment_results
    )
    
    is_significant = p_value < alpha
    
    return ExperimentResult(
        control_metric=control_mean,
        treatment_metric=treatment_mean,
        p_value=p_value,
        is_significant=is_significant
    )

# Usage
result = run_ab_test(
    control_prompt=old_prompt,
    treatment_prompt=new_prompt,
    queries=test_queries,
    metric_fn=accuracy_score
)

if result.is_significant:
    print(f"✓ Deploy! Treatment wins by {result.treatment_metric - result.control_metric:.1%}")
else:
    print(f"✗ No significant difference (p={result.p_value:.3f})")
```

---

## 🎯 Exercices Progressifs

### ✏️ Exercice 1: Setup Monitoring (Facile, 20 min)

**Objectif:** Implémenter basic monitoring

**Steps:**
```
1. Créer dashboard avec:
   - Latency P95
   - Error rate
   - Cost per query
   - User feedback ratio

2. Set alerts:
   - Latency > 2s → Slack alert
   - Error rate > 5% → Page oncall
   - Cost spike > 30% → Email

3. Review daily
```

---

### ✏️ Exercice 2: Cost Analysis & Optimization (Moyen, 30 min)

**Objectif:** Identifier opportunités d'économies

**Analysis:**
```
1. Current: 1M queries/month at $0.10 = $100K
2. Breakdown:
   - 30% repetition (cacheable): -30% = $30K
   - 50% simple (use Haiku): -70% = $35K
   - 20% complex (keep GPT-4): $20K
3. New cost: $55K
4. Savings: $45K/month!
```

---

### ✏️ Exercice 3: A/B Test Design (Avancé, 40 min)

**Objectif:** Design production A/B test

**Hypothesis:** "New system prompt improves user satisfaction"

**Design:**
```
1. Metric: User thumbs-up rate
2. Sample size: N = 3896 per variant (80% power)
3. Duration: 2 weeks
4. Analysis: Chi-square test
5. Decision rule: If p < 0.05, deploy
```

---

## 📊 Synthèse du Chapitre

| Area | Strategy | Impact | Effort |
|------|----------|--------|--------|
| **Cost** | Caching | -30-40% | ⭐⭐ |
| **Cost** | Model routing | -40-60% | ⭐⭐⭐ |
| **Latency** | Parallelization | -150ms | ⭐⭐ |
| **Latency** | Streaming | -1000ms perceived | ⭐⭐ |
| **Quality** | A/B testing | +5-15% | ⭐⭐⭐⭐ |

---

## 🎯 Évaluation & Auto-Test

### ✓ Questions de Vérification

1. **4 piliers d'observability?**
   - Réponse: Metrics, Traces, Logs, User Feedback

2. **Comment calculer break-even for fine-tuning?**
   - Réponse: Training_Cost / (Old_CPP - New_CPP)

3. **Meilleure optimisation latency?**
   - Réponse: Streaming (perceptual) + Parallel search

4. **P-value threshold pour A/B significance?**
   - Réponse: < 0.05

5. **Cost optimization sequence?**
   - Réponse: Caching → Model routing → Prompt compression

---

## 📚 Références Croisées

- → [Chapitre 7: RAG](../Chapitre_7/Retrieval_Augmented_Generation.md)
- → [Templates: Production Patterns](../../05_Annexes/Templates_prompts_reutilisables.md)

**À bientôt! 👋**
