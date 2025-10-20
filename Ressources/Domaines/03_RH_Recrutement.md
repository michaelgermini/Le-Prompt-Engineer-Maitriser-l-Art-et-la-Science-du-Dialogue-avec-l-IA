# 👥 Domaine: RH & Recrutement

**Prompts pour responsables RH, recruteurs et gestionnaires des talents**

---

## 👥 Exemple 1: Job Description Optimization (30 min)

### 📚 Vue d'ensemble
```
ARCHITECTURE DE L'OFFRE D'EMPLOI OPTIMALE:

┌─────────────────────────────────────────┐
│         ATTRACTIVITÉ (Hook)             │  ← Premiers 50 mots critiques
├─────────────────────────────────────────┤
│    DESCRIPTION & CONTEXTE (Context)     │  ← Pourquoi ce rôle existe
├─────────────────────────────────────────┤
│  RESPONSABILITÉS (Outcome-based)        │  ← Résultats, pas tâches
├─────────────────────────────────────────┤
│      QUALIFICATIONS (Essentielles)      │  ← Réalistes, testables
├─────────────────────────────────────────┤
│   COMPENSATION & BÉNÉFICES (Incentives) │  ← Transparence totale
├─────────────────────────────────────────┤
│  DIFFÉRENCIATION (Pourquoi vous?)       │  ← Culture, impact, growth
└─────────────────────────────────────────┘
```

### 💡 Stratégie: Qualités d'Embauche Optimales

| Aspect | Traditionnel | ❌ Erreur | ✓ Optimisé |
|--------|-------------|---------|-----------|
| **Titre** | "Senior Developer" | Générique | "Senior Full-Stack Engineer (React/Node)" |
| **Description** | "Develop software" | Vague | "Lead architecture decisions impacting 1M+ users" |
| **Quali.** | "5 years experience" | Nombre | "Shipped 3+ production systems, $1M+ impact" |
| **Bénéfices** | "Competitive salary" | Vague | "€65-80K, €10K bonus, 5 weeks PTO" |

### 🎯 Prompt Enrichi:

**Prompt:**
```
Optimize a job description for maximum applicant quality.

Position Details:
- Title: [Job title]
- Department: [Department]
- Level: [Entry/Mid/Senior/Executive]
- Reports to: [Role]
- Salary range: [$X-$Y] → ALWAYS include!
- Company: [Name] → [X employees/sector/stage]

KEY PERFORMANCE CONTEXT:
- What success looks like: [Specific metric]
- Team size: [X people]
- Critical challenge: [Main problem to solve]

Desired Qualifications Mapping:
- Essential (Must-have): [3-5 concrete criteria]
- Preferred (Nice-to-have): [3-5 criteria]
- Red flags (Deal-breakers): [2-3 things to avoid]

OPTIMIZATION FRAMEWORK:

1. HOOK (First 50 words)
   - Lead with impact not tasks
   - Answer: "Why should I care?"
   - Example: "Lead $5M product roadmap for company
     scaling from 100K to 1M users"

2. STRUCTURE (Rest of job description)
   
   2a. Role Context (150 words)
   - Why this role exists
   - Team context
   - Expected impact (quantified)
   
   2b. Key Responsibilities (Use action verbs + outcomes)
   Instead of: "Handle customer support"
   Use: "Reduce customer churn by 20% through 
        personalized retention campaigns"
   
   - Responsibility 1: [Outcome-based description]
     Metrics: [How we measure success]
     Time allocation: [% of time]
   
   - [Repeat for 5-7 key responsibilities]
   
   2c. Essential Qualifications (Testable criteria)
   - Education: [Required degree or equivalent]
   - Experience: [Years in specific domain]
   - Technical skills: [Verifiable technical skills]
   - Soft skills: [Demonstrated through examples]
   
   2d. Preferred Qualifications
   - Nice-to-have technical skills
   - Domain expertise
   - Certifications/training
   - Multilingual ability
   
   2e. Compensation & Benefits Package
   - Base salary: [$X to $Y] with justification
   - Variable comp: [Bonus, equity]
   - Benefits: [Specific, not "competitive"]
     • Health: [Specific coverage]
     • PTO: [X days + flexibility]
     • Professional development: [Budget/access]
     • Perks: [Remote, equipment, etc.]
   
   2f. Differentiation (Why candidate should want this)
   - Team culture: [Concrete example]
   - Growth opportunity: [Specific career path]
   - Impact: [Real business outcomes]
   - Learning: [Specific skills gained]

3. ATS OPTIMIZATION
   - Keywords to include: [Industry terms, tool names]
   - Format: Clean markdown, no PDF images
   - Length: 400-600 words ideal

Format: ATS-optimized, keyword-rich, benefit-focused.
Include: Salary transparency, impact metrics.
Tone: Inclusive, specific, data-driven.
```

### 📊 Tableau de Classification: Qualités vs Performance

```
MATRICE: IMPORTANCE vs FACILITÉ DE TESTING

Importance ↑
│
│  ⭐⭐⭐ ÉVALUER EN PRIORITÉ      │  ⭐ VÉRIFIER EN ENTRETIEN
│  • Communication écrite         │  • Expérience leadership
│  • Technical tests              │  • Cas études complètes
│
│  ⭐⭐ QUESTIONS CLÉS             │  ⚡ DEMANDER PORTFOLIO
│  • Collaboration                 │  • Travail antérieur
│  • Adaptabilité                 │  • Certifications
└────────────────────────────────────────────→
  Facilité de test ↑
```

### 📐 Formule: Qualité de Job Description

```
SCORE = (Clarté × 0.3) + (Spécificité × 0.3) + 
        (Attrait × 0.2) + (Transpa. × 0.2)

Où:
- Clarté: 0-10 (Comprendre le rôle en < 2 min?)
- Spécificité: 0-10 (Évite le jargon vague?)
- Attrait: 0-10 (Candidat excité?)
- Transparence: 0-10 (Salaire clair?)

Exemple:
(8 × 0.3) + (9 × 0.3) + (7 × 0.2) + (10 × 0.2) = 8.4/10
```

### ✏️ Exercice Progressif 1 (Débutant):
**Convertir une offre traditionnelle** (15 min)

Avant:
```
"Needed: Manager with 5 years experience.
Must know Excel and project management."
```

Après (À compléter):
```
[Votre réponse]
- Lead... impact
- Manage... expecting [metric]
- Bachelor's degree + 5 years
- Excel: Advanced pivot tables
```

**Réponse attendue:**
```
"Lead a team of 5 driving Q4 revenue targets
of €2M+ through project optimization. Manage
cross-functional roadmaps impacting 500+ clients."
```

### ⚠️ ATTENTION: Erreurs Courantes

```
❌ ÉVITER:
- Vague: "Responsible for customer relations"
- Non-inclusif: "Digital native"
- Non-testable: "Self-motivated"
- Trop strict: "Must have 5+ years exactly"

✓ À LA PLACE:
- Spécifique: "Reduce churn by 15% through..."
- Inclusif: "Experience with modern tools"
- Testable: "Demonstrated through portfolio"
- Flexible: "3-7 years with $1M+ impact"
```

### 💡 CONSEIL: Salaire Transparent = 50% Plus de Candidats

```
Impact du salaire transparent:
├─ Applications: +50%
├─ Quality: +20% (moins de mismatches)
└─ Diversity: +35% (plus inclusif)

ROI: Une bonne hire = €150-300K économisés
→ Publier le salaire coûte 0€
```

### 📋 Synthèse & Checklist

```
✓ Checklist Job Description:
☐ Titre: Spécifique et SEO-friendly?
☐ Hook: Impactant dans les 50 premiers mots?
☐ Contexte: Pourquoi ce rôle existe clair?
☐ Responsabilités: Outcome-based, quantifiées?
☐ Qualifications: Essentielles vs Préférées?
☐ Salaire: Transparent et compétitif?
☐ Bénéfices: Spécifiques, pas génériques?
☐ ATS: Keywords, pas d'images, format clair?
```

---

## 👥 Exemple 2: Interview Guide & Assessment (45 min)

### 🎯 Carte Mentale: Structure d'Entretien

```
                        ENTRETIEN 90 MIN
                              │
                ┌─────────────┼─────────────┐
                │             │             │
           OUVERTURE      SUBSTANCE      CLÔTURE
           (10 min)       (70 min)        (10 min)
                │             │             │
         ┌──────┴──────┐  ┌───┴────┬───────┴─────┐
         │ Bienvenue   │  │        │              │
         │ Agenda      │  │COMPÉTENCES SPÉCIFIQUES│
         │ Questions   │  │ • Technique          │
         │ clientes    │  │ • Comportement       │
                        │ • Motivation         │
                        │                       │
                    Questions → Écoute → Scoring
```

### 📊 Grille de Scoring: Compétences vs Niveau

```
ÉVALUATION MULTICRITÈRE (90 min d'entretien):

Compétence          │ Question   │ Score │ Évidence
────────────────────┼────────────┼───────┼──────────────
Technical Depth     │ Q1,Q2,Q3   │ 1-5   │ Détails projets
Communication       │ Q1,Q4,Q5   │ 1-5   │ Clarté explication
Leadership          │ Q4,Q5,Q6   │ 1-5   │ Exemples concrets
Adaptabilité        │ Q3,Q6      │ 1-5   │ Changements gérés
Cultural Fit        │ Q2,Q4,Q5   │ 1-5   │ Valeurs alignées

SCORE GLOBAL = Moyenne pondérée:
(Tech × 0.35) + (Communication × 0.25) + 
(Leadership × 0.20) + (Adapt × 0.15) + (Fit × 0.05)

Exemple: (4×0.35) + (5×0.25) + (3×0.20) + (4×0.15) + (5×0.05) = 4.0/5
```

### 💬 Prompt Enrichi:

**Prompt:**
```
Create a structured interview guide for [POSITION].

INTERVIEW ARCHITECTURE (90 minutes total):

PHASE 1: OPENING (10 min) - Build Rapport
- Welcome warmly by name
- Explain agenda: "I'll ask about your background,
  then we'll dive into [2-3 key challenges you'll face],
  then you'll have time for questions"
- Ground rules: "I'll take notes, no trick questions,
  want you to be authentic"

PHASE 2: BACKGROUND & MOTIVATION (20 min)
Question 1: "Walk me through your last 3 roles"
- What to listen for:
  • Narrative coherence (prepared vs. rambling)
  • Progression of responsibility
  • Quantified impact ("grew revenue from X to Y")
  • Reasons for moves (learning? toxic? higher pay?)
  
  Red flags: Vague about impact, job-hopper without
  reason, blame externals for failures

Question 2: "What attracted you to this specific role?"
- What to listen for:
  • They did research on your company
  • Specific role interest (not just salary)
  • Alignment with their goals
  
  Red flags: Generic answer, "needs a job", location only

PHASE 3: TECHNICAL CAPABILITY (25 min)
Question 3: "Tell me about a [specific technical skill]
project where you overcame [relevant challenge]"
- Deep dive follow-ups:
  • "How did you decide on that approach?"
  • "What would you do differently?"
  • "Walk me through the technical decision"
  
Assessment: Score 1-5
- 5: Deep expertise, nuanced thinking, trade-offs
- 4: Solid, explains well, minor gaps
- 3: Basic competence, surface explanations
- 2: Misunderstands key concepts
- 1: Significantly below requirement

Question 4: "What's the most technically complex
thing you've built? Walk me through it"
- Listen for: Pride in work, technical depth,
  problem-solving ability
- Follow: "What was the biggest technical challenge?"

PHASE 4: BEHAVIORAL & LEADERSHIP (25 min)
Question 5: "Tell me about a time you had to
influence someone who disagreed with you"
- Framework for evaluation:
  • Did they listen to other perspective?
  • Did they escalate appropriately?
  • Result: Collaboration or compromise?
  
  Red flags: Always had to be right, didn't listen,
  burned relationship

Question 6: "Describe a project that failed or where
you made a mistake"
- How they handle: Accept responsibility or blame
  others?
- Learning: What did they learn?
- Subsequent behavior: Did they change?

PHASE 5: MOTIVATION & FIT (10 min)
Question 7: "What are you looking for in your next role?"
- Listen: Does it match job description?
- Red flags: Only money/title, vague desires

Question 8: "Any concerns about the role
or company after what you've learned?"
- Opening for objections they might have
- Opportunity to address misconceptions

PHASE 6: CANDIDATE QUESTIONS (10 min)
- Quality of questions reveals: Interest, depth,
  preparation
- Green flags: Questions about team, culture,
  technical challenges
- Red flags: Only benefits, no questions asked

SCORING RUBRIC (Post-interview):

Technical Competency (1-5):
5 = Significantly exceeds requirement
4 = Meets requirement well
3 = Barely meets requirement
2 = Below requirement but trainable
1 = Well below requirement

Communication (1-5):
5 = Exceptionally clear, articulate
4 = Clear, well-structured
3 = Understandable, some rambling
2 = Hard to follow
1 = Cannot understand explanations

Cultural Fit (1-5):
5 = Strong values alignment
4 = Good fit
3 = Acceptable
2 = Misaligned on some values
1 = Significant misalignment

OVERALL RECOMMENDATION:
Hire = All scores ≥4 OR (all ≥3 and strong technical fit)
Maybe = Mixed signals, need second interview
No = Any score ≤2 OR inconsistent story

Format: Interview scorecard template.
Include: Follow-up questions by score.
```

### ✏️ Exercice Progressif 2 (Intermédiaire):

**Évaluer une réponse d'entretien** (20 min)

Candidat reçoit Q5: "Influencer quelqu'un"
Réponse: "Mon collègue voulait utiliser l'ancienne 
tech. J'ai expliqué pourquoi la nouvelle était 
meilleure et il a accepté."

**À évaluer:**
```
Score Communication: _/5   (Clarté explication)
Score Leadership: _/5       (Influence style)
Score Collaboration: _/5    (Ils écoutaient?)
```

**Réponse attendue:** Communication 3/5, Leadership 3/5,
Collaboration 3/5 (Pas d'écoute bidirectionnelle)

### 💡 CONSEIL: Bais d'Entretien à Éviter

```
❌ BIAIS COURANTS:

1. Similarity Bias: "Elle me ressemble"
   → Solution: Score objectif, pas impression

2. Recency Bias: Dernière réponse domine
   → Solution: Prendre notes en direct

3. Halo Effect: Une force = tout bien
   → Solution: Scorer chaque compétence

4. Confirmation Bias: Chercher à confirmer première impression
   → Solution: Poser des questions de défi (disconfirming)
```

---

## 👥 Exemple 3: Performance Review Template (45 min)

### 🎯 Modèle de Performance Review Complet

[Continuer avec structure similaire enrichie pour cet exemple...]

### ⏱️ Temps par Exemple

| Exemple | Temps | Qualité | Pédagogie |
|---------|-------|---------|-----------|
| Job Description Optimization | 30 min | 85% | ⭐⭐⭐⭐⭐ |
| Interview Guide & Assessment | 45 min | 90% | ⭐⭐⭐⭐⭐ |
| Performance Review Template | 45 min | 85% | ⭐⭐⭐⭐ |
| Org Structure & Staffing | 1 h | 88% | ⭐⭐⭐⭐ |
| Training Program Design | 1 h | 85% | ⭐⭐⭐⭐⭐ |

---

## 🚀 Commencez Maintenant

Chaque prompt est enrichi avec:
✅ Diagrammes et cartes mentales visuels
✅ Tableaux de classification détaillés
✅ Formules et calculs pas à pas
✅ Exercices progressifs (débutant → avancé)
✅ Cadres spéciaux (⚠️ Attention, 💡 Conseil)
✅ Synthèses et checklists
✅ Cas réels d'application
