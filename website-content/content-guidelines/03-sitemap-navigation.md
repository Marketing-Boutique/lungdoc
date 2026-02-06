# Sitemap & Navigation Structure

> **Purpose:** Define the website information architecture, navbar hierarchy, and URL structure for Framer development.

---

## Navigation Philosophy

**Key Principles:**
1. **5-item max** in primary navigation (cognitive load limit)
2. **Dropdown menus** for categories with 3+ pages
3. **Services visible** — high conversion intent, don't hide
4. **Mobile-first** — hamburger menu with expandable sections

---

## Primary Navigation (Desktop)

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  LOGO     │ Conditions ▼ │ Sleep & Screening ▼ │ Services ▼ │ About ▼ │ Contact │
└───────────┴──────────────┴─────────────────────┴────────────┴─────────┴─────────┘
```

### 1. Conditions (Dropdown)

| Menu Item | URL | Source File |
|-----------|-----|-------------|
| Asthma | `/conditions/asthma` | `conditions/asthma.md` |
| COPD | `/conditions/copd` | `conditions/copd.md` |
| Pulmonary Fibrosis | `/conditions/pulmonary-fibrosis` | `conditions/pulmonary-fibrosis.md` |
| Lung Nodule | `/conditions/lung-nodule` | `conditions/lung-nodule.md` |
| Pulmonary Hypertension | `/conditions/pulmonary-hypertension` | `conditions/pulmonary-hypertension.md` |
| Interstitial Lung Disease | `/conditions/ild` | `conditions/ild.md` |

---

### 2. Sleep & Screening (Dropdown)

| Menu Item | URL | Source File |
|-----------|-----|-------------|
| Sleep Apnea | `/sleep/sleep-apnea` | `sleep/sleep-apnea.md` |
| Lung Cancer Screening | `/screening/lung-cancer` | `screening/lung-cancer-screening.md` |

---

### 3. Services (Dropdown)

| Menu Item | URL | Source File |
|-----------|-----|-------------|
| Breathing Test (PFT) | `/services/breathing-test` | `services/breathing-test.md` |
| CPAP Setup & Therapy | `/services/cpap-setup` | `services/cpap-setup.md` |
| Home Sleep Test | `/services/home-sleep-test` | `services/home-sleep-test.md` |
| Nebulizer Treatment | `/services/nebulizer-treatment` | `services/nebulizer-treatment.md` |
| Oxygen Assessment | `/services/oxygen-assessment` | `services/oxygen-assessment.md` |
| Pulmonary Clearance | `/services/pulmonary-clearance` | `services/pulmonary-clearance.md` |

---

### 4. About (Dropdown)

| Menu Item | URL | Source File |
|-----------|-----|-------------|
| About Our Practice | `/about` | `about/about.md` |
| Meet Our Doctors | `/about/staff` | `about/staff.md` |
| Patient Education | `/education` | `about/education.md` |
| Insurance Accepted | `/insurance` | `insurance/insurance.md` |
| Office Tour | `/tour` | `about/tour.md` |
| Health Blog | `/blog` | `about/blog.md` |

---

### 5. Contact (Single Link)

| Menu Item | URL | Source File |
|-----------|-----|-------------|
| Contact Us | `/contact` | `contact.md` |

**CTA Button:** Add prominent "Book Appointment" or "📱 Text Us" button next to Contact

---

## Mobile Navigation

```
┌─────────────────────────────┐
│  ☰  LOGO        📱 Text Us  │
└─────────────────────────────┘
         │
         ▼ (hamburger opens)
┌─────────────────────────────┐
│  ▸ Conditions               │
│  ▸ Sleep & Screening        │
│  ▸ Services                 │
│  ▸ About                    │
│  Contact                    │
│  ─────────────────────────  │
│  📞 Call: (951) 737-5809    │
│  📱 Text: 951-287-5282      │
└─────────────────────────────┘
```

---

## Hidden SEO Pages (Not in Navigation)

These pages are discoverable via search engines and internal links but NOT shown in the main navigation.

### Symptom Pages (8)
*High search intent landing pages*

| Page | URL | Source File |
|------|-----|-------------|
| Chest Tightness | `/symptoms/chest-tightness` | `symptoms/chest-tightness.md` |
| Chronic Cough | `/symptoms/chronic-cough` | `symptoms/chronic-cough.md` |
| Daytime Sleepiness | `/symptoms/daytime-sleepiness` | `symptoms/daytime-sleepiness.md` |
| Fatigue & Breathing | `/symptoms/fatigue-breathing` | `symptoms/fatigue-breathing.md` |
| Morning Headaches | `/symptoms/morning-headaches` | `symptoms/morning-headaches.md` |
| Shortness of Breath | `/symptoms/shortness-of-breath` | `symptoms/shortness-of-breath.md` |
| Snoring | `/symptoms/snoring-treatment` | `symptoms/snoring-treatment.md` |
| Wheezing | `/symptoms/wheezing` | `symptoms/wheezing.md` |

---

### Location Pages (10)
*Local SEO landing pages for surrounding cities*

| Page | URL | Source File |
|------|-----|-------------|
| Corona | `/locations/corona` | `locations/corona.md` |
| Lake Elsinore | `/locations/lake-elsinore` | `locations/lake-elsinore.md` |
| Norco | `/locations/norco` | `locations/norco.md` |
| Riverside | `/locations/riverside` | `locations/riverside.md` |
| Menifee | `/locations/menifee` | `locations/menifee.md` |
| Murrieta | `/locations/murrieta` | `locations/murrieta.md` |
| Temecula | `/locations/temecula` | `locations/temecula.md` |
| Wildomar | `/locations/wildomar` | `locations/wildomar.md` |
| Canyon Lake | `/locations/canyon-lake` | `locations/canyon-lake.md` |
| Perris | `/locations/perris` | `locations/perris.md` |

---

### Condition + Location Pages (10)
*Hyper-local condition targeting*

| Page | URL | Source File |
|------|-----|-------------|
| Asthma Doctor Corona | `/corona/asthma-doctor` | `corona/asthma-doctor.md` |
| Asthma Specialist Lake Elsinore | `/lake-elsinore/asthma-specialist` | `lake-elsinore/asthma-specialist.md` |
| COPD Specialist Corona | `/corona/copd-specialist` | `corona/copd-specialist.md` |
| CPAP Doctor Inland Empire | `/inland-empire/cpap-doctor` | `inland-empire/cpap-doctor.md` |
| Lung Cancer Screening Corona | `/corona/lung-cancer-screening` | `corona/lung-cancer-screening.md` |
| Lung Nodule Specialist Corona | `/corona/lung-nodule-specialist` | `corona/lung-nodule-specialist.md` |
| Pulmonary Fibrosis Specialist | `/specialist/pulmonary-fibrosis` | `specialist/pulmonary-fibrosis.md` |
| Sleep Apnea Corona | `/corona/sleep-apnea` | `corona/sleep-apnea.md` |
| Sleep Apnea Doctor Riverside | `/riverside/sleep-apnea-doctor` | `riverside/sleep-apnea-doctor.md` |
| Sleep Study Lake Elsinore | `/lake-elsinore/sleep-study` | `lake-elsinore/sleep-study.md` |

---

### Insurance Pages (4)

| Page | URL | Source File |
|------|-----|-------------|
| Medicare | `/insurance/medicare` | `insurance/medicare.md` |
| Medi-Cal | `/insurance/medi-cal` | `insurance/medi-cal.md` |
| Blue Cross | `/insurance/blue-cross` | `insurance/blue-cross.md` |
| Uninsured / Self-Pay | `/insurance/self-pay` | `insurance/self-pay.md` |

---

## Internal Linking Strategy

### From Main Pages → Hidden Pages

| Main Page | Link To | Anchor Text |
|-----------|---------|-------------|
| Asthma | symptoms/wheezing | "wheezing symptoms" |
| Asthma | symptoms/chest-tightness | "chest tightness" |
| Sleep Apnea | symptoms/snoring-treatment | "snoring treatment options" |
| Sleep Apnea | symptoms/daytime-sleepiness | "excessive daytime sleepiness" |
| Sleep Apnea | services/home-sleep-test | "home sleep testing" |
| Sleep Apnea | services/cpap-setup | "CPAP therapy setup" |
| All Conditions | locations/corona | "Corona pulmonology clinic" |
| All Conditions | locations/lake-elsinore | "Lake Elsinore office" |

---

## Page Counts Summary

| Category | Count | Navigation |
|----------|-------|------------|
| **Main Pages** | 16 | In navbar |
| **Symptom Pages** | 8 | Hidden/SEO |
| **Location Pages** | 10 | Hidden/SEO |
| **Condition+Location** | 10 | Hidden/SEO |
| **Service Pages** | 6 | In navbar (Services dropdown) |
| **Insurance Pages** | 4 | Hidden/SEO (linked from main Insurance page) |
| **TOTAL** | **54** | — |

---

## Footer Navigation

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│  INLAND PULMONARY           QUICK LINKS          SERVICES         CONTACT  │
│  SPECIALISTS                                                                │
│                             Asthma               Breathing Test   Corona   │
│  Pulmonology & Sleep        COPD                 CPAP Setup       Office   │
│  Medicine in Corona &       Sleep Apnea          Home Sleep Test  ───────  │
│  Lake Elsinore              Lung Cancer                           📍 1157  │
│                             Pulmonary Fibrosis   RESOURCES        W Grand  │
│  📞 (951) 737-5809                               Patient Forms    ───────  │
│  📱 Text: 951-287-5282      ABOUT                Blog             Lake     │
│                             Our Doctors          FAQ              Elsinore │
│  © 2026 Inland Pulmonary    Insurance                             Office   │
│                             Office Tour                                    │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Schema.org Breadcrumbs

For every page, implement `BreadcrumbList` schema:

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Home",
      "item": "https://inlandpulmonary.com/"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Conditions",
      "item": "https://inlandpulmonary.com/conditions/"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "Asthma",
      "item": "https://inlandpulmonary.com/conditions/asthma"
    }
  ]
}
```

---

> [!NOTE]
> **For Framer:** Use CMS collections for hidden pages (symptoms, locations, conditions) to enable dynamic internal linking and filtering.
