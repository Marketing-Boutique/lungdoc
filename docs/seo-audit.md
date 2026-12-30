# lungdoc.us — Technical SEO Audit (pre-launch)

Audited 2026-12-30 against the Framer staging site https://propitious-action-092959.framer.app/ (all 82 URLs in its `sitemap.xml`, fetched with a browser user agent). Method: the `seo-audit`, `schema`, `ai-seo` and `site-architecture` skills from `marketingskills`, applied with scripted checks across every page: titles, meta descriptions, headings, canonicals, JSON-LD, image alt text, internal links, and text similarity between pages.

**Bottom line:** the content is in good shape. Pages run 2,000–3,300 words, every URL returns 200, and there are no broken internal links. The problems are structural: **40 pages have no internal links pointing to them**, 7 condition pages carry a broken schema placeholder, and 27 pages have no H1. All of these are Framer template or navigation fixes, and most can be done once in a shared component, not page by page.

> **Correction to `launch-checklist.md` §8:** the location, symptom, insurance and condition+location pages from `website-content/` are **already built and live on Framer**. The real problem is that nothing links to them (see P0-1). No new pages need to be built from `website-content/` for launch.

---

## P0 — fix before launch

### P0-1. 40 orphan pages and 22 weakly linked pages
The homepage and global nav link only to `/about`, `/conditions/*`, `/services/*`, `/doctors`, `/staff`, `/blog`, `/contact` and the legal pages. Nothing on the site links to:

- **All 18 city pages** (`/locations/pulmonologist-*`, `/locations/asthma-lung-doctor-corona`, `/locations/sleep-apnea-lung-doctor-lake-elsinore`)
- **7 of 8 symptom pages** (`/symptoms/*`; only chronic-cough has an inbound link)
- **All 4 insurance pages** (`/insurance/blue-cross`, `/medi-cal`, `/medicare`, `/self-pay`)
- **Condition+city pages**: `/copd-specialist-corona`, `/lung-cancer-screening-corona`, `/lung-nodule-specialist-corona`, `/sleep-apnea-doctor-riverside`, `/cpap-doctor-inland-empire/`, `/asthma-specialist-lake-elsinore/`
- `/patient-resources/education`, `/patient-resources/tour`

Weakly linked (1–2 inbound links): every `/services/*` page, `/patient-resources/insurance`, both doctor bios, all 10 blog posts (linked only from `/blog`), `/asthma-doctor-corona`, `/sleep-apnea-corona`, `/sleep-study-lake-elsinore`, `/pulmonary-fibrosis-specialist-riverside`.

Google can find these pages through the sitemap, but pages with no internal links get little crawl priority and pass on no authority, which wastes the biggest SEO asset on the site.

**Fix (Pranav):**
1. Add an **"Areas We Serve"** block to the global footer that links every city page.
2. Add a **Symptoms** group and a **Patient Resources** group (Insurance, Education, Office Tour) to the nav or footer.
3. On `/patient-resources/insurance`, link each of the 4 insurance-specific pages.
4. On each condition page, link the matching symptom pages and condition+city pages (for example, `/conditions/copd` → `/copd-specialist-corona`, `/symptoms/shortness-of-breath/`, `/symptoms/wheezing/`).
5. On each blog post, link 1–2 related condition or service pages in the body. On each condition page, link related posts.

### P0-2. Broken schema placeholder on all 7 condition pages
`/conditions/asthma`, `/copd`, `/pulmonary-fibrosis`, `/lung-nodule`, `/pulmonary-hypertension`, `/ild` and `/pulmonary-embolism` each contain a Framer embed whose JSON-LD body is the literal text `[{{Full JSON}}]`. The template was never filled in. It is invalid JSON, and because it sits inside an embed iframe, search engines would not read it as page schema anyway. The earlier checklist note that these pages "carry" schema is wrong.

**Fix:** delete the embed. Add `MedicalWebPage` + `MedicalCondition` JSON-LD in **Page Settings → Custom Code → `<head>`**, the same way `/conditions/lung-cancer-screening` and `/conditions/sleep-apnea` already do it correctly. Use those two pages as the model.

### P0-3. 27 pages have no H1; 4 have several
Each of these pages has its main title styled as an H2:
- All 8 `/symptoms/*` pages
- All 10 blog posts
- `/asthma-doctor-corona`, `/sleep-apnea-corona`, `/copd-specialist-corona`, `/lung-cancer-screening-corona`, `/lung-nodule-specialist-corona`, `/cpap-doctor-inland-empire/`, `/pulmonary-fibrosis-specialist-riverside`
- `/locations/pulmonologist-bloomington`, `/patient-resources/education`

Pages with more than one H1:
- `/` has 6: "Breathe Better." and "Live Better." twice each (desktop and mobile variants), plus "BEST OF 2026 AWARD WINNER" twice
- `/contact` ("Contact Us" and "Patient Portal Access")
- `/patient-resources/tour` and `/hipaa-notice-of-privacy-practices` (duplicated by breakpoint variants)

**Fix:** in each page template, set the hero title's tag to H1 (Framer: text layer → Tag). On the homepage, keep a single H1 and set the award badge and the duplicate breakpoint copy to `p` or `div`.

### P0-4. Doctor bio pages: placeholder content, no schema
`/doctors/dranoopmaheshwari` and `/doctors/dryounghleemd`:
- Still show **"Working hours: 7 Hours"**, which is a template placeholder.
- Are thin, at about 445 words each. The final copy in [`doctor-profiles-fix.md`](doctor-profiles-fix.md) fixes this.
- Have **no JSON-LD at all**.
- Have titles of 80 and 76 characters, so search results cut them off.

**Fix:** paste in the bios (already in Pranav's queue), remove the "Working hours" field, and add `Physician` JSON-LD (name, `medicalSpecialty`, `alumniOf`, `hospitalAffiliation`, `worksFor` → the clinic, `sameAs` → the NPI registry URL). Shorter titles: `Dr. Anoop Maheshwari, MD, FCCP | Pulmonologist | IPS` and `Dr. Young H. Lee, MD | Pulmonologist | IPS`.

### P0-5. Copy-paste error on the snoring page
On `/symptoms/snoring-treatment/`, the first section heading reads **"Understanding Excessive Daytime Sleepiness"**, copied from the daytime-sleepiness page. Check that the section body below it is about snoring too.

### P0-6. `/thank-you` is indexable and listed in the sitemap
The form-confirmation page should not appear in search results. **Fix:** Page Settings → turn off "Show in search engines" (this adds `noindex` and removes the page from the sitemap).

### P0-7. Already known and confirmed still live
- The "Dr. Charles Young" testimonial is **still on the homepage** (confirmed in today's crawl).
- The "Made in Framer" badge is present on every page (Fenil's track).

---

## P1 — fix before launch (the gate is "fix everything first")

### P1-1. Location page duplication and doorway-page risk
The 18 city pages share **75% of their text on average** (pairwise range 67–81%). Several target cities 25–45 miles from either office (Fontana, Ontario, Rancho Cucamonga, San Bernardino, Bloomington, Loma Linda, Yucaipa, Grand Terrace). Google's doorway-page guidance targets exactly this pattern: near-identical city-swapped pages for areas with no physical presence.

**Fix (decision needed from Fenil):** either
- (a) make each page genuinely local: drive time and route to the nearest office, the local hospitals that refer patients, area air-quality or Valley Fever notes, and a city-specific FAQ, aiming for under 50% overlap; or
- (b) keep full pages only for the cities closest to the offices (Corona, Lake Elsinore, Norco, Eastvale, Riverside, Temecula, Murrieta, Menifee, Wildomar, Canyon Lake, Perris, Sun City), and noindex or merge the far ones into a single "Inland Empire" page.

Recommendation: (b) for launch, then (a) over time.

### P1-2. Keyword cannibalization and inconsistent URL patterns
Several URLs target the same query with different slug patterns:

| Query | Competing pages |
|---|---|
| asthma doctor Corona | `/asthma-doctor-corona`, `/locations/asthma-lung-doctor-corona`, `/conditions/asthma` |
| pulmonologist / sleep doctor Lake Elsinore | `/locations/sleep-apnea-lung-doctor-lake-elsinore` (titled "Pulmonologist Near Me in Lake Elsinore"), `/sleep-study-lake-elsinore` |
| sleep apnea Corona | `/sleep-apnea-corona`, `/conditions/sleep-apnea` |

Other inconsistencies: trailing slashes are mixed (`/symptoms/*/`, `/cpap-doctor-inland-empire/` and `/asthma-specialist-lake-elsinore/` have them, everything else doesn't), and `/locations/pulmonologist-grand-terraces` misspells the city name (it's Grand Terrace).

**Launch is the cheapest time to fix slugs, because no rankings exist yet.** Recommendation: give each primary query one owner page. Rename the Corona office page to `/locations/corona` and the Lake Elsinore office page to `/locations/lake-elsinore`, retitle them as office pages (address, hours, map, doctors), and drop trailing slashes. Each condition+city page should link up to its condition page and its office page, with distinct title and H1 intent.

### P1-3. Schema gaps on the remaining pages
| Page(s) | Current | Add |
|---|---|---|
| Homepage | one `MedicalBusiness` covering both addresses | One `MedicalClinic` per office (address, `geo`, `openingHoursSpecification`, phone), linked by `parentOrganization` to a single `MedicalOrganization`. Use the same block, from a shared component, on `/contact` and both office pages. |
| Blog posts (10) | none | `BlogPosting` (headline, `datePublished`, `dateModified`, `author` → `Physician` Dr. Maheshwari, image) |
| Doctor bios | none | `Physician` (see P0-4) |
| `/locations/pulmonologist-bloomington`, `-canyon-lake`, `/cpap-doctor-inland-empire/` | none | Same `MedicalClinic` + `areaServed` block the other city pages use |
| `/locations/pulmonologist-perris` | `MedicalClinic` without `areaServed` | Add `areaServed` |
| `/doctors`, `/conditions`, `/patient-resources/*` | none | `BreadcrumbList`, plus `CollectionPage` on hub pages |
| All pages | — | `BreadcrumbList` sitewide via template |

Note: many pages carry `FAQPage` markup. Google stopped showing FAQ rich results in May 2026, so it's harmless but earns nothing. Don't spend time adding more of it.

### P1-4. Titles and meta descriptions
- **Titles over 60 characters (9):** `/conditions/copd` (75), `/pulmonary-fibrosis` (87), `/lung-nodule` (84), `/pulmonary-hypertension` (80), `/ild` (84), `/pulmonary-embolism` (72), both doctor bios (80, 76), `/hipaa-notice-of-privacy-practices` (64). Pattern to use: `{Condition} Specialist in Corona & Lake Elsinore | IPS`.
- **Meta descriptions over 160 characters (22):** most of the city pages, `/about`, `/staff`, `/services/cpap-setup`, `/services/pulmonary-clearance`, `/patient-resources/insurance`, `/patient-resources/tour`, `/lung-nodule-specialist-corona`, `/symptoms/snoring-treatment/`, `/asthma-doctor-corona`, `/blog/managing-copd-during-cold-and-flu-season`. Trim to 150–155 characters.
- **Too short:** `/doctors` (51 characters). Write a full 140–155 character description that names both doctors.

### P1-5. Image alt text
The homepage has 28 of 91 images without alt text, and `/patient-resources/insurance` has 28 of 58 (likely the insurer logos: give them alt text like "Anthem Blue Cross"). Every page also has a few unlabeled images from shared components (2–5 per page). Leave decorative images empty on purpose, but logos, doctor photos and office photos need descriptive alt text.

---

## Domain cutover (Fenil's track) — SEO requirements

### Redirect map for the old WordPress site
The old site has no sitemap (every sitemap URL returns 404), so this map comes from crawling its links. Set these up as **301 redirects in Framer** (Site Settings → Redirects) before the DNS switch:

| Old URL (lungdoc.us) | New URL |
|---|---|
| `/about-us/` | `/about` |
| `/affiliations/` | `/about` (or `/doctors` if hospital affiliations move to the bios) |
| `/contact-us/` | `/contact` |
| `/staff/` | `/staff` (trailing slash; confirm Framer handles it) |
| `/services/` | `/conditions` (the new site has no `/services` index page) |
| `/covid-vaccine/` | `/` |
| `/documents/` | patient forms page (see below) |
| `/registration.pdf`, `/consent.pdf`, `/hipaaform.pdf`, `/privacy.pdf`, `/release.pdf` | re-hosted copies (see below) |

**Patient forms gap:** the old site serves 5 patient PDFs (registration, consent, HIPAA form, privacy, records release) from the site root. The new site references forms only on the HIPAA notice page and does not host these files. After cutover they will 404, and patients or referring offices with saved links will lose them. **Decide where the forms live** (upload them to Framer, or link to the patient portal) and redirect the old PDF URLs there.

### Cutover checklist
1. **Keep the `pp.lungdoc.us` DNS record.** The patient portal runs on that subdomain and is linked from every page (248 links). Changing only the apex and `www` records for Framer must leave it untouched.
2. Lower the TTL on the apex and `www` records 24–48 hours before the switch.
3. Add the 301s above in Framer before switching DNS.
4. After the switch, check that canonicals change from `propitious-action-092959.framer.app` to `https://lungdoc.us` (Framer does this automatically when the custom domain is set as primary; every page currently points at the staging host). Also check that the `framer.app` host 301-redirects to the custom domain, so the staging copy doesn't compete in search results.
5. Pick one host (`lungdoc.us` or `www`), redirect the other to it, and submit `https://lungdoc.us/sitemap.xml` in Google Search Console (Domain property).
6. Update the website URL in the Google Business Profile listings for both offices.

---

## What's already good
- All 82 sitemap URLs return 200. There are no broken internal links, and `robots.txt` is clean.
- Every page has a unique title, a meta description and a self-referencing canonical.
- Content depth is strong: 2,000–3,300 words on condition, service, symptom and city pages, with a physician byline on blog posts (good for E-E-A-T).
- Correct schema is already in place on `/conditions/lung-cancer-screening`, `/conditions/sleep-apnea`, the service pages, the symptom pages, most city pages, `/contact` and `/about`. Use these as templates for the gaps.
- The viewport meta tag is correct. Framer serves pages pre-rendered, so search engines get full HTML.

## Suggested order for Pranav
1. Template-level fixes, each done once and applied everywhere: H1 tags (P0-3), the footer "Areas We Serve" and Symptoms links (P0-1), and the sitewide schema component (P1-3).
2. Condition-page schema replacement (P0-2) and `/thank-you` noindex (P0-6).
3. Doctor bios + `Physician` schema (P0-4), testimonial removal (P0-7), snoring-page heading (P0-5).
4. Titles, descriptions and alt text (P1-4, P1-5).
5. Slug consolidation (P1-2) and location-page pruning (P1-1), after Fenil decides.
