# 🚀 Guide de Démarrage Rapide

**Commencez à maîtriser le prompt engineering en 30 minutes!**

---

## 📍 Pour Aller Vite: Les 10 Règles d'Or

### 1️⃣ Soyez Explicite
❌ Mauvais: "Fais quelque chose"
✅ Bon: "Écris un email de 100 mots à un client pour le remercier"

### 2️⃣ Donnez du Contexte
❌ Mauvais: "Traduis ça"
✅ Bon: "Traduis cet email commercial du français à l'anglais, garde le ton professionnel"

### 3️⃣ Définissez le Format
❌ Mauvais: "Donne-moi une liste"
✅ Bon: "Donne-moi une liste JSON avec les éléments et leurs descriptions"

### 4️⃣ Utilisez des Exemples (Few-Shot)
❌ Mauvais: "Classe ça"
✅ Bon: "Classe comme POSITIF ou NÉGATIF:
  'J'adore!' → POSITIF
  'C'est nul' → NÉGATIF
  'Franchement moyen' → ?"

### 5️⃣ Montrez le Raisonnement (Chain-of-Thought)
❌ Mauvais: "Résous: 17 × 23"
✅ Bon: "Résous étape par étape: 17 × 23
  Étape 1: 17 × 20 = ...
  Étape 2: 17 × 3 = ...
  Étape 3: ..."

### 6️⃣ Utilisez Température Basse pour Faits
```python
temperature = 0.0  # Pour: Code, données, faits
temperature = 0.7  # Pour: Conversations, contenu general
temperature = 1.2  # Pour: Créativité, brainstorm
```

### 7️⃣ Mettez les Infos Critiques au Début ou à la Fin
❌ Mauvais: Info importante au milieu d'un long contexte
✅ Bon: Important au début, contexte au milieu, question à la fin

### 8️⃣ Précisez le Rôle
❌ Mauvais: "Résume ça"
✅ Bon: "Tu es un expert juridique. Résume ce contrat en termes simples"

### 9️⃣ Itérez et Mesurez
- Testez votre prompt
- Collectez le feedback
- Améliorez progressivement
- Mesurez la qualité

### 🔟 Testez avec Plusieurs Modèles
- GPT-3.5 pour rapport Q/P
- GPT-4 pour reasoning complexe
- Claude pour nuance et sécurité
- Llama local si données sensibles

---

## ⏱️ Votre Premier Prompt (2 minutes)

### Modèle Simple

```
Tu es [RÔLE].

Contexte:
- Je travaille sur [PROJET]
- Mon public est [TYPE]

Tâche:
Fais [ACTION] en suivant ces règles:
1. [RÈGLE 1]
2. [RÈGLE 2]
3. [RÈGLE 3]

Format:
[EXEMPLE ou FORMAT SOUHAITÉ]

Constraints:
- Pas plus de [NOMBRE] mots
- Évite [ÉLÉMENTS À ÉVITER]
```

### Exemple Concret

```
Tu es un copywriter e-commerce expert.

Contexte:
- Je vends des casques audio premium
- Mon public est des amateurs de musique 20-40 ans
- Je veux augmenter les conversions

Tâche:
Écris une description produit accrocheuse en suivant ces règles:
1. Focus sur les bénéfices, pas juste les specs
2. Crée de l'urgence (édition limitée)
3. Inclus un appel à l'action clair

Format:
- Titre: [TITRE PERCUTANT]
- Description: [2-3 paragraphes]
- Call-to-action: [CTA]

Contraintes:
- Pas plus de 200 mots
- Évite le jargon technique
```

---

## 📊 Test & Iterate en 10 Minutes

```python
from openai import OpenAI

client = OpenAI()

# Votre prompt
prompt = """Tu es un expert marketing.
Écris un titre d'email pour [SUJET]"""

# Test 1: Température basse (professionnel)
response1 = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": prompt}],
    temperature=0.5,
    max_tokens=100
)

# Test 2: Température haute (créatif)
response2 = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": prompt}],
    temperature=1.2,
    max_tokens=100
)

# Comparez les résultats
print("Professionnel:", response1.choices[0].message.content)
print("Créatif:", response2.choices[0].message.content)

# Itérez: améliquez le prompt basé sur les résultats
```

---

## 🎯 Cas d'Usage Rapides

### Cas 1: Génération de Code

```
Tu es un expert Python.

Écris une fonction pour [DESCRIPTION].

Exigences:
- Type hints
- Commentaires explicatifs
- Gestion d'erreurs
- Exemple d'utilisation

```python
# Placer le code ici
```
```

### Cas 2: Résumé de Document

```
Résume ce document en [NOMBRE] points clés.

Document:
---
[COLLER LE TEXTE]
---

Format:
- Point 1: [DESCRIPTION]
- Point 2: [DESCRIPTION]

Tone: [PROFESSIONNEL/CASUAL]
```

### Cas 3: Classification

```
Classe le texte en l'une des catégories: [CAT1, CAT2, CAT3]

Texte: "[TEXTE]"

Définitions:
- [CAT1]: [DESCRIPTION]
- [CAT2]: [DESCRIPTION]
- [CAT3]: [DESCRIPTION]

Réponds format JSON:
{
  "category": "...",
  "confidence": 0.0-1.0,
  "reasoning": "..."
}
```

### Cas 4: Brainstorm Créatif

```
Je veux explorer [SUJET].

Génère:
1. 5 idées innovantes
2. 10 questions profondes
3. 5 cas d'usage pratiques
4. 3 obstacles + solutions

Format: Listes numérotées avec brèves explications.
```

---

## ✅ Checklist de Qualité

Avant de déployer votre prompt, vérifiez:

- [ ] **Clarté :** Le prompt est-il sans ambiguïté?
- [ ] **Complétude :** Y a-t-il assez de contexte?
- [ ] **Exemples :** Y a-t-il des exemples concrets?
- [ ] **Format :** Le format de réponse est-il défini?
- [ ] **Contraintes :** Les limites sont-elles claires?
- [ ] **Testabilité :** Peux-tu mesurer la qualité?
- [ ] **Itérabilité :** Comment vas-tu l'améliorer?

---

## 🛠️ Outils Recommandés

### API & Modèles
```bash
# Installation
pip install openai anthropic google-generativeai

# Ou utiliser les interfaces web:
# - ChatGPT (openai.com)
# - Claude (claude.ai)
# - Gemini (gemini.google.com)
```

### Frameworks
```bash
pip install langchain langchain-community
pip install jupyter notebook
```

### Évaluation
```bash
pip install trulens-eval ragas
```

---

## 📈 Progression Suggérée

### Semaine 1: Les Basiques
- [ ] Jour 1-2: Lire Chapitre 1 (LLM Fundamentals)
- [ ] Jour 3-4: Lire Chapitre 2 (Anatomie d'un Prompt)
- [ ] Jour 5-7: Pratiquer 10 prompts simples

### Semaine 2: Techniques Essentielles
- [ ] Jour 1-3: Few-shot learning (Chapitre 3)
- [ ] Jour 4-5: Chain-of-Thought (Chapitre 4)
- [ ] Jour 6-7: Pratiquer 5 prompts avancés

### Semaine 3: Applications
- [ ] Jour 1-2: Code generation (Chapitre 7)
- [ ] Jour 3-4: Data analysis (Chapitre 8)
- [ ] Jour 5-7: Votre premier projet complet

### Semaine 4: Production
- [ ] Jour 1-3: Lire Chapitres 11-12 (Évaluation & Sécurité)
- [ ] Jour 4-7: Déployer en production + itérer

---

## 💡 Cas Réel : De Zéro à Pro en 30 Min

### Le Problème
"Je dois résumer 50 documents techniques pour mon équipe"

### Étape 1: Prompt Initial (2 min)
```
Résume ce document.
```

### Étape 2: Amélioration (5 min)
```
Résume ce document technique en 150 mots.
Format: Points clés uniquement.
Audience: Managers non-techniques.
```

### Étape 3: Optimisation (10 min)
```
Tu es un expert technique chevronné.

Résume ce document en 150 mots maximum.

Contexte:
- Audience: Managers sans background technique
- Objectif: Décision rapide

Focus sur:
1. Problème résolu
2. Impact commercial
3. Ressources requises

Format:
---
PROBLÈME: [Description]
SOLUTION: [Description]
IMPACT: [Description]
RESSOURCES: [Description]
---

Style: Clair, direct, sans jargon
```

### Étape 4: Validation (5 min)
Testez sur 3-5 documents, recueillez du feedback

### Étape 5: Déploiement (8 min)
```python
# Intégrez dans votre workflow
import openai

def resume_doc(text):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{
            "role": "user",
            "content": f"""[Votre prompt optimisé]\n\nDocument:\n{text}"""
        }],
        temperature=0.5,
        max_tokens=200
    )
    return response.choices[0].message.content

# Résumez tous les docs
for doc in documents:
    summary = resume_doc(doc)
    print(summary)
```

**Résultat:** 50 documents résumés en ~2-3 minutes (vs 4-5 heures manuellement)! 🎉

---

## 🆘 Dépannage Courant

### Problème: Réponses courtes ou répétitives

**Cause :** Température trop basse
**Solution:**
```python
temperature = 0.7  # au lieu de 0.0
# ou
temperature = 1.0  # pour plus de créativité
```

### Problème: Réponses off-topic ou bizarres

**Cause :** Instructions pas claires
**Solution:**
- Ajoutez plus de contexte
- Donnez des exemples
- Définissez le format explicitement

### Problème: Hallucinations / Fausses infos

**Cause :** Modèle génère ce qui est probable, pas ce qui est vrai
**Solution:**
```python
# Utilisez RAG (Retrieval-Augmented Generation)
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Pinecone

# Ou utilisez des faits fournis
prompt += """Basé UNIQUEMENT sur ces faits:
{facts}
"""
```

### Problème: Performance lente

**Cause :** Context window trop gros, modèle pas optimisé
**Solution:**
```python
# Utilisez GPT-3.5 au lieu de GPT-4 (5-10x plus rapide)
# Compressez le contexte (résumez d'abord)
# Utilisez streaming pour l'UX
```

---

## 📚 Ressources Supplémentaires

### Lire Après
- Chapitre 2: Anatomie d'un Prompt
- Chapitre 3: Taxonomy des Prompts
- Chapitre 4: Conception Contexte & Rôles
- Chapitre 5: Prompt Chaining & Agents

### Pratiquer
- Templates dans `05_Annexes/Templates_prompts_reutilisables.md`
- Exemples de code dans `Ressources/Exemples_code/`

### Approfondir
- Glossaire technique: `05_Annexes/Glossaire_technique.md`
- Synthèses visuelles: `Syntheses_Visuelles/Infographies.md`

---

## 🎓 Conseils Finaux

### DO ✅
- Soyez explicite et clair
- Testez régulièrement
- Itérez basé sur le feedback
- Documentez vos prompts efficaces
- Partagez vos succès

### DON'T ❌
- Ne supposez pas que le modèle comprend implicitement
- Ne testez qu'avec un seul modèle
- N'oubliez pas les exemples
- Ne déployez pas sans validation
- N'ignorez pas les erreurs du modèle

---

## 🚀 C'est Parti!

Allez maintenant:

1. **Ouvrez votre outil IA préféré** (ChatGPT, Claude, Gemini)
2. **Essayez votre premier prompt** (voir section "Cas d'Usage Rapides")
3. **Itérez 2-3 fois** pour l'améliorer
4. **Mesurez les résultats** (qualité, temps économisé)
5. **Documentez ce qui marche**

**Et voilà! Vous êtes maintenant un Prompt Engineer!** 🎉

---

**Questions? Consultez le Glossaire ou les Chapitres détaillés.**

**Bon prompting! 🚀**
