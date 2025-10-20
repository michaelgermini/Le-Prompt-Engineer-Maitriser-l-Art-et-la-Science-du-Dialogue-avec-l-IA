# 📖 Chapitre 11 : Multimodal & Les Frontières du Prompt Engineering

**Pages : 25 | Durée d'étude : 3-4 heures | Niveau : Expert**

## 🎯 Objectifs du Chapitre

À la fin de ce chapitre, vous saurez :

- [ ] Maîtriser les prompts multimodaux (texte + image + son)
- [ ] Utiliser DALL·E, Midjourney, et Claude Vision
- [ ] Créer des workflows multi-médias
- [ ] Anticiper les évolutions futures du PE
- [ ] Préparer vos systèmes pour la prochaine génération

---

## 11.1 — Text-to-Image: Prompt Engineering pour DALL·E & Midjourney

### 📊 Spectre des Modèles Image

```
DALL·E 3:
├─ Strengths: Quality, coherence, text rendering
├─ Weakness: Slower (20-60s)
└─ Best for: Professional, detailed imagery

Midjourney:
├─ Strengths: Artistic, style consistency, speed
├─ Weakness: Sometimes abstract/dreamlike
└─ Best for: Creative, stylized outputs

Stable Diffusion:
├─ Strengths: Open-source, fast, customizable
├─ Weakness: Lower quality than DALL·E 3
└─ Best for: Self-hosted, cost-sensitive
```

### 🎨 Prompt Anatomy for Image Generation

```
SIMPLE (30% quality):
"A cat"

GOOD (70% quality):
"A fluffy orange tabby cat sitting on a sunny windowsill,
 photorealistic, sharp details, warm lighting"

EXCELLENT (95% quality):
"A fluffy orange tabby cat with green eyes, sitting on a 
 vintage wooden windowsill. Background: blurred garden,
 golden hour sunlight streaming through window. Style: 
 photorealistic, 8K, professionally lit. Mood: peaceful,
 cozy. Artist: professional pet photographer. Lighting:
 warm, natural, soft shadows."

FORMULA BREAKDOWN:
Subject + Attributes + Style + Lighting + Mood + Artist
```

### 💡 Advanced Image Prompting Techniques

#### Technique 1: Style Transfer via Artist References
```
BASIC: "A landscape painting"
STYLED: "A landscape painting in the style of Bob Ross"
ADVANCED: "A landscape painting combining:
  - Color palette: Thomas Cole (Hudson River School)
  - Technique: Bob Ross (soft, dreamy)
  - Composition: Ansel Adams (dramatic)
  Result: Highly specific artistic outcome
```

#### Technique 2: Negative Prompting
```
DALL·E 3 POSITIVE PROMPT:
"A professional portrait, natural lighting"

MIDJOURNEY POSITIVE PROMPT:
"A professional portrait, natural lighting
 --negate: blurry, low quality, distorted, ugly"

Result: Reduces unwanted artifacts by 60-80%
```

#### Technique 3: Iterative Refinement
```
ITERATION 1:
"A futuristic city"
Output: Generic sci-fi cityscape

ITERATION 2 (Feedback):
"A futuristic city with bioluminescent buildings,
 inspired by Blade Runner 2049"
Output: Better, but too dark

ITERATION 3 (Refinement):
"A futuristic city with glowing green/blue
 bioluminescent buildings, bright daylight,
 inspired by Blade Runner 2049, detailed, 4K"
Output: Excellent ✓

Total iterations for perfect image: 3-5
```

---

## 11.2 — Vision Models: Claude Vision, GPT-4V

### 🖼️ What Can Vision Models Do?

```
┌──────────────────────────────────────────────────────┐
│         VISION MODEL CAPABILITIES                    │
├──────────────────────────────────────────────────────┤
│                                                      │
│ BASIC IMAGE UNDERSTANDING                           │
│ ├─ Object detection                                 │
│ ├─ Scene description                                │
│ ├─ Text reading (OCR)                               │
│ └─ Accuracy: 95%+                                   │
│                                                      │
│ INTERMEDIATE ANALYSIS                               │
│ ├─ Document understanding                           │
│ ├─ Chart/graph interpretation                       │
│ ├─ Visual data extraction                           │
│ └─ Accuracy: 85-95%                                │
│                                                      │
│ ADVANCED REASONING                                  │
│ ├─ Anomaly detection                                │
│ ├─ Quality assessment                               │
│ ├─ Medical imaging interpretation                   │
│ └─ Accuracy: 80-92% (with human validation)        │
│                                                      │
│ EDGE CASES                                          │
│ ├─ Tiny text in images                              │
│ ├─ Degraded/historical photos                       │
│ ├─ Multi-language text                              │
│ └─ Accuracy: 40-70% (needs backup systems)         │
│                                                      │
└──────────────────────────────────────────────────────┘
```

### 💻 Vision Model Prompt Patterns

#### Pattern 1: Document Analysis
```python
import anthropic
from pathlib import Path

client = anthropic.Anthropic()

def analyze_invoice(image_path: str) -> dict:
    """Extract data from invoice image"""
    
    with open(image_path, "rb") as f:
        image_data = f.read()
    
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        messages=[{
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": "image/jpeg",
                        "data": image_data.hex()
                    }
                },
                {
                    "type": "text",
                    "text": """Analyze this invoice and extract:
1. Invoice number
2. Date
3. Vendor name
4. Total amount
5. Line items (description, quantity, unit price)

Return as JSON."""
                }
            ]
        }]
    )
    
    return response.content[0].text

# Usage
invoice_data = analyze_invoice("invoice.jpg")
print(invoice_data)
```

#### Pattern 2: Quality Inspection
```
PROMPT FOR QA:
"You are a quality inspector. Analyze this product photo:
1. Are there any defects? (YES/NO + location)
2. Packaging quality (1-10)
3. Overall appearance (1-10)
4. Pass/Fail inspection

Be strict: Only PASS if 9+ rating and no defects."
```

#### Pattern 3: Comparative Analysis
```
PROMPT FOR COMPARISON:
"Compare these two screenshots:
1. What's different between them?
2. Which is better UX and why?
3. What improvements would you suggest?

Return: Structured analysis"
```

---

## 11.3 — Audio & Multimodal Workflows

### 🔊 Audio + Text Workflows

```
┌─────────────────────────────────────────────────────┐
│       AUDIO WORKFLOW (Speech → Action)              │
├─────────────────────────────────────────────────────┤
│                                                     │
│  STAGE 1: Speech Recognition                       │
│  Audio file → Whisper API → Transcription         │
│  (Supports 99 languages, 99% accuracy)            │
│                                                     │
│  STAGE 2: NLP Processing                           │
│  Transcription → Intent detection → Parameters     │
│  "Book me a flight to NYC next Friday"            │
│    → Intent: Book flight                           │
│    → Params: destination=NYC, date=next_friday    │
│                                                     │
│  STAGE 3: Action Execution                         │
│  Parameters → API calls → Confirmation            │
│  "Booking confirmed for NYC, Friday Oct 18"       │
│                                                     │
│  STAGE 4: Speech Synthesis                         │
│  Confirmation → TTS → Audio response              │
│  User hears: "Your flight is booked..."           │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### 🎬 Multi-Modal Orchestration Example

```python
class MultimodalOrchestrator:
    """Coordinate text, image, audio, video"""
    
    def process_video_with_narration(self, video_path: str) -> str:
        """Process video: extract frames, analyze, generate narration"""
        
        # STEP 1: Extract key frames
        frames = self.extract_frames(video_path)
        
        # STEP 2: Analyze each frame
        descriptions = []
        for frame in frames:
            desc = self.vision_model(frame, 
                "Describe this scene in one sentence")
            descriptions.append(desc)
        
        # STEP 3: Generate coherent narration
        narration = self.text_model(
            f"Create a smooth narration for these scenes:\n" +
            "\n".join(descriptions)
        )
        
        # STEP 4: Synthesize audio
        audio = self.text_to_speech(narration)
        
        # STEP 5: Combine with video
        output = self.merge_audio_video(video_path, audio)
        
        return output

# Usage
orch = MultimodalOrchestrator()
result = orch.process_video_with_narration("my_video.mp4")
# Output: Full video with professional narration!
```

---

## 11.4 — Future Trends & Emerging Technologies

### 🚀 What's Coming in Prompt Engineering

```
2025-2026:

1. REASONING MODELS (o1, o3, etc)
   ├─ Deep thinking before answering
   ├─ Better complex problem solving
   └─ Impact: +30% accuracy on hard tasks

2. REAL-TIME AGENTS
   ├─ Always-on reasoning
   ├─ Instant reactions
   └─ Use case: Trading, monitoring

3. SPECULATIVE DECODING
   ├─ Generate multiple continuations in parallel
   ├─ 2-3x faster generation
   └─ Same quality, lower latency

4. MIXTURE OF EXPERTS
   ├─ Route to specialized models
   ├─ 10x more expert capabilities
   └─ Better accuracy per task

5. UNIFIED MODELS
   ├─ One model for text, image, audio, video
   ├─ Better multimodal understanding
   └─ Simpler orchestration
```

### 📈 Prompt Engineering Evolution

```
STAGE 1 (Now):
├─ Manual prompt writing
├─ Trial-and-error optimization
└─ Prompt as code/config

STAGE 2 (2025):
├─ Automated prompt generation
├─ ML-based optimization
└─ Prompt as data (learned)

STAGE 3 (2026+):
├─ Self-improving prompts
├─ Automatic context awareness
└─ Prompting becomes implicit

IMPLICATION: PE becomes less about manual writing,
            more about system design
```

---

## 🎯 Exercices Progressifs

### ✏️ Exercice 1: Image Generation (Facile, 20 min)

**Objectif:** Master image prompting

**Task:**
```
Generate 3 variations:
1. Simple: "A cat"
2. Detailed: Add style, lighting, mood
3. Advanced: Include artist reference + negative

Compare outputs and score 1-10
```

---

### ✏️ Exercice 2: Vision Model Analysis (Moyen, 30 min)

**Objectif:** Use Claude Vision for document extraction

**Task:**
```
1. Find a receipt/invoice image
2. Use Claude Vision to extract all data
3. Validate vs manual reading
4. Measure accuracy %
```

---

### ✏️ Exercice 3: Multimodal Workflow (Avancé, 45 min)

**Objectif:** Build complete workflow

**Workflow:**
```
Input: Image + question
→ Vision analyze
→ Retrieved context (RAG)
→ Generate answer with citations
→ Include related images

End-to-end multimodal system!
```

---

## 📊 Synthèse du Chapitre

| Technology | Maturity | Impact | Effort |
|------------|----------|--------|--------|
| **Image Gen** | Production | High | ⭐⭐ |
| **Vision Models** | Production | High | ⭐⭐ |
| **Audio Integration** | Beta | Medium | ⭐⭐⭐ |
| **Unified Models** | Research | Very High | ⭐⭐⭐⭐ |

---

## 📚 Références Croisées

- → [Chapitre 9: Advanced Applications](../Chapitre_9/Applications_Specialisees.md)
- → [Annexes: Multimodal Templates](../../05_Annexes/Templates_prompts_reutilisables.md)

**À bientôt! 👋**
