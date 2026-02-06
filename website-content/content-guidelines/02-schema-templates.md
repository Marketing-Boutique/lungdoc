# Schema Markup Templates

All pages must include appropriate JSON-LD schema. Copy, customize, and validate at [schema.org/validator](https://validator.schema.org/).

---

## 1. MedicalClinic (Site-Wide)

Include on homepage and about page:

```json
{
  "@context": "https://schema.org",
  "@type": "MedicalClinic",
  "name": "Inland Pulmonary Specialists",
  "description": "Pulmonology and sleep medicine specialists serving Corona and Lake Elsinore, CA",
  "url": "https://lungdoc.us",
  "telephone": "+19517375809",
  "medicalSpecialty": ["Pulmonary Disease", "Sleep Medicine", "Critical Care"],
  "availableService": [
    {"@type": "MedicalTest", "name": "Pulmonary Function Testing"},
    {"@type": "MedicalTest", "name": "Home Sleep Apnea Testing"},
    {"@type": "MedicalProcedure", "name": "Bronchoscopy"},
    {"@type": "MedicalTherapy", "name": "CPAP Therapy"}
  ],
  "areaServed": {
    "@type": "GeoCircle",
    "geoMidpoint": {
      "@type": "GeoCoordinates",
      "latitude": "33.8753",
      "longitude": "-117.5664"
    },
    "geoRadius": "40000"
  },
  "employee": [
    {
      "@type": "Physician",
      "name": "Dr. Anoop Maheshwari, M.D., F.C.C.P.",
      "medicalSpecialty": "Pulmonary Disease",
      "sameAs": ["https://www.healthgrades.com/physician/dr-anoop-maheshwari-2kyst"]
    },
    {
      "@type": "Physician",
      "name": "Dr. Young H. Lee, M.D.",
      "medicalSpecialty": "Pulmonary Disease"
    }
  ]
}
```

---

## 2. Symptom Pages

```json
{
  "@context": "https://schema.org",
  "@type": "MedicalWebPage",
  "name": "[Symptom] Diagnosis & Treatment - Corona & Lake Elsinore",
  "description": "Expert [symptom] evaluation at Inland Pulmonary Specialists",
  "mainEntity": {
    "@type": "MedicalSymptom",
    "name": "[Symptom Name]",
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
    "name": "Dr. Anoop Maheshwari, M.D., F.C.C.P.",
    "sameAs": ["https://www.healthgrades.com/physician/dr-anoop-maheshwari-2kyst"]
  }
}
```

---

## 3. Condition Pages

```json
{
  "@context": "https://schema.org",
  "@type": "MedicalWebPage",
  "name": "[Condition] Treatment - Corona & Lake Elsinore",
  "mainEntity": {
    "@type": "MedicalCondition",
    "name": "[Condition Name]",
    "alternateName": ["[Alternative names]"],
    "associatedAnatomy": {
      "@type": "AnatomicalStructure",
      "name": "Lungs"
    },
    "riskFactor": [
      {"@type": "MedicalRiskFactor", "name": "Smoking"},
      {"@type": "MedicalRiskFactor", "name": "Air Pollution"}
    ],
    "possibleTreatment": [
      {"@type": "MedicalTherapy", "name": "[Treatment]"}
    ]
  },
  "author": {
    "@type": "Physician",
    "name": "Dr. Anoop Maheshwari, M.D., F.C.C.P."
  }
}
```

---

## 4. Location Pages

```json
{
  "@context": "https://schema.org",
  "@type": "MedicalBusiness",
  "name": "Inland Pulmonary Specialists - [City]",
  "description": "Pulmonologist in [City], CA serving [areas]",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "[Street Address]",
    "addressLocality": "[City]",
    "addressRegion": "CA",
    "postalCode": "[ZIP]"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": "[lat]",
    "longitude": "[long]"
  },
  "telephone": "+19517375809",
  "openingHoursSpecification": {
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
    "opens": "09:00",
    "closes": "16:00"
  },
  "areaServed": ["[City 1]", "[City 2]", "[City 3]"]
}
```

---

## 5. FAQPage (Required on ALL pages)

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "[Question 1]",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "[Answer under 200 words]"
      }
    },
    {
      "@type": "Question",
      "name": "[Question 2]",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "[Answer under 200 words]"
      }
    }
  ]
}
```

---

## 6. Service Pages

```json
{
  "@context": "https://schema.org",
  "@type": "MedicalWebPage",
  "name": "[Service Name] in Corona & Lake Elsinore",
  "mainEntity": {
    "@type": "MedicalTest",
    "name": "[Service/Test Name]",
    "usedToDiagnose": {
      "@type": "MedicalCondition",
      "name": "[Condition diagnosed]"
    }
  },
  "provider": {
    "@type": "MedicalClinic",
    "name": "Inland Pulmonary Specialists"
  }
}
```

---

## Validation Checklist

Before publishing, validate all schema at:
- [Google Rich Results Test](https://search.google.com/test/rich-results)
- [Schema.org Validator](https://validator.schema.org/)

Common errors to avoid:
- Missing required fields (name, @type)
- Invalid URLs in sameAs
- Incorrect date formats
- Nested quotes breaking JSON
