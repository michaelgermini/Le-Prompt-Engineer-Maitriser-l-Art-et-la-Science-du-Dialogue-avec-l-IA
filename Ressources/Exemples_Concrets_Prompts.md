# 🎯 Exemples Concrets de Prompts - Prêts à Copier-Coller

**Des prompts réels et testés que vous pouvez utiliser IMMÉDIATEMENT**

---

## 1️⃣ GÉNÉRATION DE CODE

### Exemple 1A: Fonction Simple (5 min)

**Prompt à copier:**
```
Generate a Python function that validates email addresses.

Requirements:
- Input: email string
- Output: True if valid, False if invalid
- Constraints: Use only stdlib (no regex), handle edge cases
- Include: Docstring with examples

Return as code block with comments.
```

**Résultat attendu:**
```python
def is_valid_email(email: str) -> bool:
    """
    Validate email format.
    
    Examples:
    >>> is_valid_email("test@example.com")
    True
    >>> is_valid_email("invalid.email")
    False
    """
    # Implementation...
```

---

### Exemple 1B: API Endpoint Complet (20 min)

**Prompt à copier:**
```
Create a FastAPI endpoint for user authentication.

Specification:
- Method: POST /auth/login
- Accept: email, password (from JSON body)
- Validate: Email format, password length >= 8
- Return: {user_id, token} if success
- Error: Return proper HTTP status codes

Include:
- Pydantic models for request/response
- Error handling with meaningful messages
- Password hashing (use bcrypt)
- JWT token generation
- Full working code

Format: Python code block, production-ready.
```

**Temps moyen:** 2-3 min de génération + 5 min de test = 8 min total

---

### Exemple 1C: Data Pipeline (30 min)

**Prompt à copier:**
```
Create a Python data processing script.

Task:
1. Read CSV file with columns: date, amount, category
2. Parse dates (handle multiple formats)
3. Remove duplicates keeping first occurrence
4. Calculate: sum, avg, count per category
5. Output: JSON with results

Requirements:
- Use pandas
- Handle errors gracefully
- Add logging (INFO level)
- Memory efficient (process in chunks for large files)
- Include docstring and usage examples

Include:
- Full working code
- Error handling
- Example output

Format: Python script, copy-paste ready.
```

---

## 2️⃣ CRÉATION DE CONTENU

### Exemple 2A: Blog Post SEO (45 min)

**Prompt à copier:**
```
Create a blog post about "AI in Healthcare".

Specifications:
- Audience: Hospital administrators (non-technical)
- Length: 1200 words
- Tone: Professional but accessible
- SEO keywords: AI healthcare, medical AI, automation

Structure:
- Title: Include keyword (50-60 chars)
- Meta description: 155 chars for CTR
- Intro: Problem + promise (150 words)
- Section 1: Current challenges (250 words)
  * Include 2 statistics
  * Dollar impact
- Section 2: AI solutions today (250 words)
  * 3 use cases
  * Real example
  * ROI percentage
- Section 3: Implementation roadmap (250 words)
  * 3 key steps
  * Timeline
  * Common obstacles
- Conclusion: Summary + CTA (100 words)

Include:
- All stats from 2024-2025
- 1 expert quote
- 1 case study
- Clear CTA

Format: Markdown ready to publish.
```

**Résultat:** Article publication-ready en ~10 min

---

### Exemple 2B: Email Sequence 3 Emails (30 min)

**Prompt à copier:**
```
Create a 3-email sequence to convert leads to customers.

Product: SaaS project management tool
Audience: Small business owners (5-50 employees)
Goal: Get them to sign up for free trial

Email 1 - Hook (Day 1):
- Subject: Curiosity gap, benefit-focused (50 chars)
- Body: Problem statement + hook (150 words)
- CTA: Soft (link to learn more)

Email 2 - Value (Day 3):
- Subject: Reference to Email 1
- Body: Deep value + story + data (200 words)
- Social proof: Include testimonial
- CTA: Medium (consider free trial)

Email 3 - Conversion (Day 5):
- Subject: Urgency + scarcity
- Body: Success story + proof + price (180 words)
- CTA: Hard (sign up now)

Requirements:
- Personalization: [Name], [Company]
- Mobile-friendly (short lines)
- Unsubscribe link included
- Professional but friendly tone

Format: Copy-ready emails with subject lines.
```

---

### Exemple 2C: LinkedIn Post Viral (5 min)

**Prompt à copier:**
```
Create a LinkedIn post about "AI productivity tips".

Requirements:
- Length: 300-500 characters
- Opening: Hook that stops scroll (must be strong!)
- Body: Clear takeaway (1-2 main points)
- Include: Emoji (2-3 strategic)
- CTA: Specific action (comment, share, follow)
- Hashtags: 3-5 relevant

Hook styles to try:
1. Question that resonates
2. Surprising statistic
3. Common mistake correction

Format: Copy-paste ready for LinkedIn.
```

---

## 3️⃣ DATA ANALYSIS & INSIGHTS

### Exemple 3A: Customer Churn Analysis (45 min)

**Prompt à copier:**
```
Analyze this customer churn data.

Dataset schema:
- customer_id: int
- signup_date: date
- churn_date: date (NULL if active)
- plan_type: string (basic, pro, enterprise)
- monthly_spend: float
- support_tickets: int
- usage_hours: int
- country: string

Sample data:
[Paste first 10 rows here]

Analysis needed:
1. Overall churn rate (% and absolute)
2. Churn by plan type (which plans leak most?)
3. Correlation: support tickets ↔ churn
4. Cohort analysis: retention by signup month
5. Key churn drivers (top 3)

Output:
- Executive summary (1 paragraph)
- Key findings (5 bullets with metrics)
- Root causes analysis
- 3-5 recommendations with estimated impact
- Suggested next steps

Format: Clear metrics + narrative + recommendations.
```

---

### Exemple 3B: Quick Sales Dashboard (30 min)

**Prompt à copier:**
```
Create SQL queries for sales dashboard.

Database schema:
[Describe your tables]

I need these metrics:
1. Total revenue YTD
2. Revenue this month
3. Revenue vs target
4. Top 5 products by revenue
5. Sales by region
6. Pipeline health (deals by stage)

For each:
- Write efficient SQL
- Expected result format
- Recommended refresh frequency

Include:
- Full SQL queries
- Suggested visualizations
- Any performance considerations

Format: Copy-paste ready SQL.
```

---

## 4️⃣ BUSINESS TASKS

### Exemple 4A: Market Analysis Brief (1 hour)

**Prompt à copier:**
```
Analyze the market for [PRODUCT].

Research:
- Market size (TAM)
- Growth rate
- Main competitors (3-5)
- Customer segments
- Pricing landscape

Deliverables:
1. Market overview (2 paragraphs)
2. Competitive landscape (comparison table)
3. Customer segments with personas
4. Pricing strategy recommendations
5. Go-to-market suggestions
6. Risks and opportunities
7. Estimated market entry costs

Include specific data and sources.
Format: Executive report format.
```

---

### Exemplo 4B: Product Roadmap Outline (45 min)

**Prompt à copiar:**
```
Create a product roadmap for [PRODUCT].

Context:
- Current stage: [MVP/Growth/Scale]
- Users: [Number]
- Key metrics: [List]
- Constraints: [Budget, timeline, resources]

Roadmap structure (12 months):
- Q1: [Foundation features]
- Q2: [Growth features]
- Q3: [Scaling features]
- Q4: [Polish and optimization]

For each quarter:
- 3-5 key features
- User impact
- Effort estimate (small/medium/large)
- Priority (must-have/nice-to-have)

Include: Dependencies, milestones, success metrics.
Format: Clear, stakeholder-ready document.
```

---

## 5️⃣ ADVANCED EXAMPLES

### Exemple 5A: Self-Improving Prompt (Meta-prompting)

**Prompt à copier:**
```
Improve this prompt for better results:

[PASTE YOUR ORIGINAL PROMPT HERE]

Analyze for:
1. Clarity: Are instructions crystal clear?
2. Specificity: Are requirements explicit?
3. Examples: Are there helpful examples?
4. Format: Is output format defined?
5. Constraints: Are limitations clear?

Then generate an IMPROVED VERSION that:
- Uses more specific language
- Adds examples if missing
- Defines clear output format
- Adds edge case handling
- Improves organization

Format: Show both original and improved with explanations.
```

---

### Exemple 5B: A/B Test Headlines (10 min)

**Prompt à copier:**
```
Generate 10 alternative headlines for this article:

CURRENT: "How to Get Started with AI"

Generate:
- 5 "curiosity gap" variations (make them curious)
- 5 "benefit-focused" variations (show clear value)

Requirements:
- Each 50-60 characters
- Include keyword if possible
- Rank all 10 by estimated click-through rate

Format:
Curiosity Gap:
1. [Headline] (CTR estimate: X%)
...

Benefit-Focused:
6. [Headline] (CTR estimate: X%)
...
```

---

### Exemple 5C: Complex Analysis Chain

**Prompt à copier:**
```
Multi-step analysis: Dataset → Insights → Recommendations.

STEP 1 - Explore Data:
[Paste dataset schema]
Generate initial summary (5 key observations)

STEP 2 - Deep Dive Analysis:
Based on Step 1, identify:
- Patterns
- Anomalies
- Correlations
- Trends

STEP 3 - Actionable Insights:
For each finding from Step 2:
- Business implication
- Recommended action
- Expected impact

STEP 4 - Prioritization:
Rank all recommendations by:
- Impact (high/medium/low)
- Effort (easy/medium/hard)
- Urgency (critical/soon/later)

Output: Executive summary with prioritized actions.
```

---

## ✅ QUICK REFERENCE

### Réglages Paramètres (Temperature, etc)

```
TASK TYPE                TEMPERATURE    TOP_P    MAX_TOKENS
─────────────────────────────────────────────────────────
Code generation         0.3            0.9      2000
Creative content        0.8            0.95     1500
Data analysis          0.2            0.8      1000
Brainstorming          0.9            0.99     1500
Customer support       0.5            0.9      500
Technical docs         0.3            0.8      2000
Marketing copy         0.7            0.95     800
```

---

## 🎯 QUICK START (Démarrer AUJOURD'HUI)

**Choix 1: Copier un exemple ci-dessus et l'adapter à vos besoins**

**Choix 2: Utiliser le template suivant pour TOUT:**

```
You are an expert in [DOMAIN].

Task: [CLEAR ACTION]

Context:
- Audience: [WHO]
- Goal: [WHY]
- Constraints: [LIMITS]

Requirements:
- [REQUIREMENT 1]
- [REQUIREMENT 2]
- [REQUIREMENT 3]

Format: [HOW TO RETURN]

Return: [WHAT TO INCLUDE]
```

---

## 📊 Expected Results

| Example | Time | Quality | Ready to Use |
|---------|------|---------|--------------|
| Simple function | 2 min | 90% | +5 min tweaks |
| Blog post | 10 min | 85% | +15 min edit |
| Email | 5 min | 80% | +10 min polish |
| Analysis | 15 min | 75% | +30 min review |

---

## 🚀 VOUS ÊTES PRÊT!

Prenez un exemple, adaptez-le, et utilisez-le MAINTENANT! 👊
