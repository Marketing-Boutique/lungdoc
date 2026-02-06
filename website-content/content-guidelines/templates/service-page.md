# Service Page Template

> **Target:** Hidden service pages (6 total)
> **Word Count:** 1,000+ words | **Byte Target:** 3,000+

---

## Metadata Section

```markdown
# [Service Name] in Corona & Lake Elsinore

**URL:** `/services/[service-slug]/`

**Title Tag:** [Service Name] Corona & Lake Elsinore | Inland Pulmonary Specialists

**Meta Description:** Need [service]? Available at Inland Pulmonary Specialists in Corona. [Key benefit]. Board-certified pulmonologists. Text 951-287-5282.

---
```

---

## Content Structure

### 1. Snippet Bait (REQUIRED)

```markdown
> "[Service] is a [brief description] used to [diagnose/treat/monitor] [conditions]. At Inland Pulmonary Specialists in Corona and Lake Elsinore, our board-certified pulmonologists perform [service] in-office, often with same-day results."
```

---

### 2. Hero Section

```markdown
## Hero Section

**Headline:** [Service Name] Available at Our Offices

**Subheadline:** Convenient, expert care close to home

**CTA:** 📱 Text Us: 951-287-5282 | 📞 Call: (951) 737-5809
```

---

### 3. What Is This Service

```markdown
## What is [Service]?

[2-3 paragraph explanation of the service - what it is, how it works, what it measures]

[For tests: Explain what the test measures and why it matters]
[For treatments: Explain how the treatment works and expected outcomes]

**At Inland Pulmonary Specialists:** [Unique aspect of how we provide this service - equipment, experience, convenience]
```

---

### 4. Who Needs This

```markdown
## Who Needs [Service]?

Your doctor may recommend [service] if you:

- [Symptom/indication 1]
- [Symptom/indication 2]
- [Symptom/indication 3]
- [Symptom/indication 4]

**Common conditions we diagnose/treat with [service]:**
- [Condition 1]
- [Condition 2]
- [Condition 3]
```

---

### 5. What to Expect

```markdown
## What to Expect During [Service]

### Before Your Appointment
- [Preparation instruction 1]
- [Preparation instruction 2]

### During the [Test/Treatment]
1. [Step 1 - what happens]
2. [Step 2 - what happens]
3. [Step 3 - what happens]

**Duration:** Approximately [X] minutes

### After Your [Test/Treatment]
- [What to expect]
- [When you'll get results]
- [Follow-up process]
```

---

### 6. Why Choose Us

```markdown
## Why Choose Inland Pulmonary Specialists for [Service]

✓ **In-office convenience** - No hospital visit required
✓ **Board-certified pulmonologists** interpreting results
✓ **Same-day results** - Quick turnaround on most tests
✓ **Experienced staff** - Thousands of [services] performed
✓ **Insurance accepted** - Most plans including Medicare
```

---

### 7. FAQ Section (5+ Questions)

```markdown
## Frequently Asked Questions About [Service]

### What is [service] used for?
[Answer]

### How long does [service] take?
[Answer]

### Is [service] painful?
[Answer]

### How should I prepare for [service]?
[Answer]

### Will my insurance cover [service]?
Most insurance plans cover [service] when medically necessary. Contact us to verify your coverage.

### How do I schedule [service]?
Text us at 951-287-5282 or call (951) 737-5809 to schedule.
```

---

### 8. CTA Section

```markdown
## Schedule Your [Service]

Ready to get answers? Contact Inland Pulmonary Specialists today.

📱 **Text Us** (Fastest): 951-287-5282
📞 **Call**: (951) 737-5809

**Locations:**
- Corona: 1157 W Grand Blvd, Corona, CA 92882
- Lake Elsinore: 31571 Canyon Estates Dr, Suite 219
```

---

### 9. Schema Markup

```json
{
  "@context": "https://schema.org",
  "@type": "MedicalWebPage",
  "name": "[Service] in Corona & Lake Elsinore",
  "mainEntity": {
    "@type": "MedicalTest",
    "name": "[Service Name]",
    "usedToDiagnose": [
      {"@type": "MedicalCondition", "name": "[Condition 1]"},
      {"@type": "MedicalCondition", "name": "[Condition 2]"}
    ]
  },
  "provider": {
    "@type": "MedicalClinic",
    "name": "Inland Pulmonary Specialists"
  }
}
```

---

## ✅ Pre-Publish Checklist

- [ ] Snippet bait with service name and location
- [ ] Clear explanation of what service is
- [ ] Who needs it (indications)
- [ ] Step-by-step process
- [ ] 5+ FAQs
- [ ] Schema markup
- [ ] Word count 1,000+
