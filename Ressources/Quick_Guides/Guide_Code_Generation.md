# 🚀 Quick Guide: Code Generation avec Prompt Engineering

**Durée:** 1 heure | **Niveau:** Intermédiaire | **ROI:** 10x productivité**

---

## 📋 Quick Checklist - Avant de commencer

- [ ] Modèle choisi (Claude 3.5 Sonnet recommandé pour code)
- [ ] Langage de programmation spécifié
- [ ] Requirements/contraintes listées
- [ ] Format de sortie défini (Markdown, JSON, etc)

---

## 🎯 Template Principal: Code Generation

### Version 1: Simple (Snippets)

```prompt
Generate a [LANGUAGE] function to [GOAL].

Requirements:
- Input: [type/format]
- Output: [type/format]
- Constraints: [performance/style]

Return as code block with comments.
```

**Exemple:**
```prompt
Generate a Python function to validate email addresses.

Requirements:
- Input: string
- Output: boolean
- Constraints: Use only stdlib, PEP 8 style

Return as code block with comments.
```

### Version 2: Production (Complete Systems)

```prompt
You are an expert [LANGUAGE] developer.

Create a [COMPONENT] with:
1. Functionality: [detailed spec]
2. Error handling: [types to catch]
3. Testing: [what to test]
4. Documentation: [docstrings + comments]
5. Performance: [expected complexity]

Architecture:
- Structure: [classes/modules]
- Dependencies: [allowed packages]
- Style guide: [PEP 8/Google/etc]

Return:
1. Complete implementation
2. 3 test cases
3. Usage example

Format: Python code blocks with markdown explanations.
```

---

## 💡 3 Use Cases Réels

### Case 1: API Endpoint (20 minutes)

**Prompt:**
```
Create a FastAPI endpoint for user registration.

Requirements:
- Accept: email, password, username
- Validate: email format, password strength (8+ chars, 1 special)
- Hash: password with bcrypt
- Store: in SQLite database
- Return: user_id, token
- Error handling: duplicate email, weak password

Include:
- Full endpoint code
- Request/response models
- Error responses with proper HTTP codes
- Setup instructions
```

**Résultats attendus:**
- 50-80 lignes de code production-ready
- Temps: 2-3 min de génération
- Quality: 95%+ (juste minor tweaks)

---

### Case 2: Data Processing Pipeline (30 minutes)

**Prompt:**
```
Create a Python data pipeline that:

1. Input: CSV file (1M+ rows)
2. Processing:
   - Parse dates (handle multiple formats)
   - Remove duplicates (keep first occurrence)
   - Filter: rows where amount > 0
   - Group by category
   - Calculate: sum, avg, count per group
3. Output: JSON file with results

Requirements:
- Use pandas
- Memory efficient (chunk processing for large files)
- Logging at INFO level
- Handle errors gracefully

Include:
- Main function with parameters
- Error handling
- Logging setup
- Usage example
```

**Résultats attendus:**
- 100-150 lignes
- Prêt pour production
- Time: 3-5 min

---

### Case 3: Testing Suite (25 minutes)

**Prompt:**
```
Create comprehensive pytest tests for this function:

[PASTE YOUR FUNCTION HERE]

Test cases should cover:
1. Happy path (normal input)
2. Edge cases (empty, None, max value)
3. Error cases (invalid types, out of bounds)
4. Performance (if applicable)

Include:
- Fixtures if needed
- Clear test names
- Assertions with meaningful messages
- At least 10 test cases

Format: Complete pytest file ready to run.
```

---

## 📊 Matrice de Qualité

```
Score = (Correctness × Completeness × Readability)^(1/3)

EXCELLENT (0.90+):
✓ Code works without errors
✓ All requirements met
✓ Well documented
✓ Follows style guide

GOOD (0.75-0.89):
✓ Works with minor tweaks
✓ 90% requirements met
✓ Some comments missing
✗ Minor style issues

ACCEPTABLE (0.60-0.74):
~ Works after review
~ 75% requirements met
~ Limited documentation
~ Style issues present

REJECT (<0.60):
✗ Doesn't work
✗ Major gaps
✗ Poor readability
```

---

## 🛠️ Workflows par Complexité

### Workflow 1: Simple Function (15 min)

```
1. Write prompt (2 min)
   → Function purpose + inputs/outputs
   
2. Generate (2 min)
   → Copy from LLM
   
3. Quick test (5 min)
   → Run with sample inputs
   
4. Polish (3 min)
   → Fix any issues
   
5. Deploy (3 min)
   → Add to codebase
```

### Workflow 2: Medium System (1 hour)

```
1. Detailed spec (10 min)
   → Break into modules
   → List all functions needed
   
2. Generate modules (20 min)
   → 1 module at a time
   → Test each independently
   
3. Integration (15 min)
   → Connect modules
   → Test full flow
   
4. Documentation (10 min)
   → Add README
   → Usage examples
   
5. Deployment (5 min)
```

### Workflow 3: Complex Application (4+ hours)

```
1. Architecture design (30 min)
   → Decompose into layers
   → Identify dependencies
   → Design interfaces
   
2. Generate per layer (90 min)
   → Backend layer first
   → Then business logic
   → Then API/UI
   
3. Integration & testing (60 min)
   → Full integration tests
   → Load testing
   → Error scenarios
   
4. Documentation (30 min)
   → Architecture docs
   → API docs
   → Deployment guide
   
5. Code review (30 min)
   → Security review
   → Performance review
   → Style consistency
```

---

## ⚡ Hacks & Tips

### Hack 1: Multi-language Generation
```prompt
Generate same logic in Python AND JavaScript:

[your spec]

Return as two separate code blocks,
clearly labeled.
```
Result: 2 implementations in seconds!

### Hack 2: Generate Tests WITH Code
```prompt
Generate [FUNCTION] WITH tests.

Output format:
1. Function implementation
2. Pytest test suite (min 5 tests)
3. Usage example

All in one response!
```

### Hack 3: Incremental Refinement
```
Iteration 1: "Generate basic X"
(Review output)

Iteration 2: "Add error handling to [specific function]"
(Review)

Iteration 3: "Optimize for performance"
(Review)

= Continuous improvement loop!
```

---

## 📈 Expected Performance

```
Metric                Without AI      With Good PE    Gain
────────────────────────────────────────────────────────
Time to write code    8 hours         1 hour          8x
Lines per hour        50 LOC/hr       400 LOC/hr      8x
Quality (first draft) 40%             80%             2x
Test coverage         50%             90%             1.8x
Documentation        30%             85%             2.8x
```

---

## 🚨 Common Pitfalls

| Mistake | Fix |
|---------|-----|
| Too vague spec | Add exact inputs/outputs/constraints |
| Missing context | Specify language, framework, version |
| No error handling | Explicitly ask for try/except blocks |
| Poor variable names | Ask for clear, semantic names |
| No tests | Include "with test cases" in prompt |

---

## ✅ Quality Checklist

```
Before using generated code:

□ Syntax valid? (try to import/run)
□ Meets all requirements?
□ Error handling present?
□ Follows style guide?
□ Has comments/docstrings?
□ Testable? (has clear inputs/outputs)
□ Performance acceptable?
□ Security reviewed? (no SQL injection, etc)
□ Handles edge cases?

All checked = Production ready!
```

---

## 📚 Next Steps

1. **Try now:** Generate 1 simple function
2. **This week:** Build 1 small system
3. **This month:** Deploy 1 production component
4. **Ongoing:** Build expertise through practice

**Time to code with AI: NOW!** 🚀
