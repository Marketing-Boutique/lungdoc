# Symptom Page Template

> **Target:** Hidden symptom pages (8 total)
> **Word Count:** 1,200+ words | **Byte Target:** 4,000+

---

## Metadata Section

```markdown
# [Symptom] Doctor in Corona & Lake Elsinore

**URL:** `/conditions/[symptom-slug]/`

**Title Tag:** [Symptom] Doctor Corona & Lake Elsinore | Inland Pulmonary Specialists

**Meta Description:** Suffering from [symptom]? Our pulmonologists in Corona diagnose the underlying cause. Board-certified specialists. Text 951-287-5282 for appointment.

---
```

---

## Content Structure

### 1. Snippet Bait (REQUIRED - Top of Page)

> Write 30-50 words answering: "What is this symptom and who treats it?"
> Include: entity triple + location + action

**Template:**
```markdown
> "[Symptom definition] can signal various conditions. At Inland Pulmonary Specialists in Corona and Lake Elsinore, board-certified pulmonologists Dr. Anoop Maheshwari and Dr. Young Lee diagnose the underlying cause using [specific tests] and create personalized treatment plans."
```

**Example (Chronic Cough):**
> "A cough lasting more than 8 weeks is chronic cough—and it has a treatable cause. At Inland Pulmonary Specialists in Corona and Lake Elsinore, we systematically evaluate the 'cough triad': post-nasal drip, cough-variant asthma, and acid reflux."

---

### 2. Hero Section

```markdown
## Hero Section

**Headline:** [Empathetic statement about the symptom]

**Subheadline:** Expert Diagnosis & Treatment in Corona & Lake Elsinore

**CTA:** 📱 Text Us (Fastest): 951-287-5282 | 📞 Call: (951) 737-5809
```

---

### 3. Experience-First Introduction

> Use first-person voice. Reference local context.

**Template:**
```markdown
## Understanding [Symptom]

In our Corona and Lake Elsinore pulmonology practice, we see patients struggling with [symptom] every week. Many have been [common patient experience: dismissed by other doctors, tried OTC remedies, been anxious about underlying cause].

[Symptom] isn't just uncomfortable—it's your body signaling something that deserves expert evaluation. [Brief explanation of why symptom matters].

**Experience Signal:** [Reference Dr. Maheshwari's relevant experience or a unique practice insight]
```

---

### 4. Common Causes (Entity-Rich)

```markdown
## What Causes [Symptom]?

Our pulmonologists evaluate [symptom] for multiple underlying causes:

### Respiratory Causes
- **[Cause 1]** - [1 sentence explanation + who's at risk]
- **[Cause 2]** - [1 sentence explanation + who's at risk]

### Other Medical Causes
- **[Cause 3]** - [Brief explanation]
- **[Cause 4]** - [Brief explanation]

### Environmental Triggers (Inland Empire Specific)
- Santa Ana wind events
- I-15 corridor diesel particulate exposure
- Wildfire smoke (seasonal)
```

---

### 5. Diagnostic Process

```markdown
## How We Diagnose [Symptom]

At Inland Pulmonary Specialists, we use a systematic approach:

1. **Comprehensive History** - We listen to your story—when it started, what makes it better or worse, other symptoms
2. **Physical Examination** - [Specific exam findings we look for]
3. **Diagnostic Testing** - [List specific tests: PFT, pulse ox, imaging, etc.]

**Our Corona office** has on-site [list capabilities: spirometry, pulse oximetry, etc.] for same-day results.
```

---

### 6. Treatment Options

```markdown
## Treatment for [Symptom]

Treatment depends on the underlying cause. Our approach:

| Underlying Cause | Treatment Approach |
|-----------------|-------------------|
| [Cause 1] | [Treatment] |
| [Cause 2] | [Treatment] |
| [Cause 3] | [Treatment] |

**Our Philosophy:** We focus on treating the cause, not just masking symptoms.
```

---

### 7. When to Seek Care (Red Flags)

```markdown
## When to See a Pulmonologist for [Symptom]

**Schedule an appointment if:**
- [Time-based trigger: symptom lasting X weeks]
- [Severity trigger: symptom doing X]
- [Associated symptom trigger]

**Seek emergency care if:**
- [Emergency symptom 1]
- [Emergency symptom 2]
```

---

### 8. FAQ Section (REQUIRED - 5-7 Questions)

```markdown
## Frequently Asked Questions About [Symptom]

### What causes [symptom]?
[Answer - 50-100 words]

### When should I see a doctor for [symptom]?
[Answer - 50-100 words]

### How is [symptom] diagnosed?
[Answer - 50-100 words]

### Can [symptom] be cured?
[Answer - 50-100 words]

### What tests will I need?
[Answer - 50-100 words]

### Do you accept my insurance for [symptom] treatment?
We accept most major insurance plans including Medicare and Medi-Cal. Contact us to verify your specific coverage.

### How do I schedule an appointment?
The fastest way is to text us at 951-287-5282. You can also call (951) 737-5809.
```

---

### 9. CTA Section

```markdown
## Get Expert Care for [Symptom]

Stop suffering in silence. Our Corona and Lake Elsinore pulmonologists can diagnose the cause and create a treatment plan tailored to you.

📱 **Text Us** (Fastest): 951-287-5282
📞 **Call**: (951) 737-5809

**Locations:**
- Corona: 1157 W Grand Blvd, Corona, CA 92882
- Lake Elsinore: 31571 Canyon Estates Dr, Suite 219, Lake Elsinore, CA 92532
```

---

### 10. Schema Markup (REQUIRED)

```json
{
  "@context": "https://schema.org",
  "@type": "MedicalWebPage",
  "name": "[Symptom] Diagnosis & Treatment - Corona & Lake Elsinore",
  "description": "Expert [symptom] evaluation by board-certified pulmonologists",
  "mainEntity": {
    "@type": "MedicalSymptom",
    "name": "[Symptom]",
    "associatedAnatomy": {
      "@type": "AnatomicalStructure",
      "name": "Respiratory System"
    },
    "possibleTreatment": [
      {"@type": "MedicalTherapy", "name": "[Treatment 1]"},
      {"@type": "MedicalTherapy", "name": "[Treatment 2]"}
    ]
  },
  "author": {
    "@type": "Physician",
    "name": "Dr. Anoop Maheshwari, M.D., F.C.C.P."
  }
}
```

---

## ✅ Pre-Publish Checklist

- [ ] Snippet bait present (30-50 words)
- [ ] First-person voice throughout
- [ ] Hyper-local hook (Corona/Lake Elsinore, environmental factors)
- [ ] Entity-triple sentences
- [ ] 5-7 FAQs with natural language questions
- [ ] Full schema markup
- [ ] Word count 1,200+
- [ ] All CTAs have text number as primary
