# lungdoc.us — Go-Live Gap Checklist

Compiled 2026-12-29. Site under review: https://propitious-action-092959.framer.app/ (target domain: lungdoc.us). Gate: fix everything below before launch.

## 1. Domain + Framer branding — owner-handled, separate track
Fenil has registrar/DNS access and is running domain cutover + removing the Framer badge/edit-pencil as his own task, outside Pranav's queue. Not blocking anything below. (Found 2026-12-29: `lungdoc.us` is registered and resolving via Cloudflare, currently serving an old WordPress site, not this Framer build — cutover plan lives with Fenil.)

## 2. Privacy Policy — content ready, Pranav just pastes it in
Final copy is written: **[`website-privacy-policy.md`](website-privacy-policy.md)**. Paste it onto `/privacy-policy`, replacing the current HIPAA-template content there. Leave `/hipaa-notice-of-privacy-practices` untouched — that page is already correct and is a separate document. One bracketed line in the doc needs a quick confirmation from the clinic (where form submissions land internally) before publishing; everything else is final as written.

## 3. Testimonials (still open)
Homepage testimonial carousel still has a mismatched review: **"Dr. Charles Young new location... 1157 Grand Blvd"** — references a doctor not on staff (only Dr. Maheshwari and Dr. Lee are listed). Raw/unverified Google reviews are still used sitewide.
- Action: remove the Dr. Charles Young review immediately; request verified, permissioned testimonials from actual IPS patients, or curate only confirmed-accurate existing reviews.

## 4. Doctor profiles — content ready, Pranav just pastes it in
Full fields for both doctors, sourced and ready to drop into the profile pages (no research needed from Pranav): **[`doctor-profiles-fix.md`](doctor-profiles-fix.md)**. Dr. Maheshwari's is complete and final. Dr. Lee's is backed by his verified NPI registry record (license A99013, board specialties); ship it now, add the one remaining line (med school/residency) once the clinic answers a single follow-up question.

## 5. Minor / fast-follow
- Contact form "Reason for Visit" field defaults to "New Patient - General Pulmonary" instead of "Select…" — should default to no selection.
- Facebook footer icon — confirm it points to the actual IPS Facebook Page, not a generic link.

## 6. Technical SEO check (this audit, 2026-12-29)
- **Mobile-friendly:** viewport meta tag present and correct (`width=device-width`) — OK.
- **Schema/JSON-LD:** Homepage has one `MedicalBusiness` schema block (name, both addresses, phone, medical specialties, services) — good baseline, but:
  - Only the homepage carries it; inner pages checked (`/doctors`, `/services/cpap-setup`) have **no JSON-LD** at all. Condition pages (`/conditions/lung-nodule`) do carry one.
  - Missing `Physician`/`Person` schema for each doctor, no `AggregateRating`/`Review` schema tied to the (to-be-curated) testimonials, no per-location `MedicalClinic` schema distinguishing Corona vs. Lake Elsinore hours.
  - Action for Pranav/dev: add `Physician` schema on doctor bio pages, split `MedicalBusiness` into per-location entries with correct hours, and carry the schema block onto every page via template, not ad hoc per page.
- Full `seo-audit`/`ai-seo`/`schema` skill pass from the `marketingskills` repo against the rest of the page set (service pages, blog, about) is still pending — queued as the next step before go-live sign-off.

## 7. Status summary (what's confirmed fixed, from live-site check 2026-12-29)
✅ Imagery (lung nodule, pulmonary hypertension, LDCT/screening) — correct
✅ Text/Call contact numbers — correct everywhere checked
✅ Contact form DOB + insurance ID fields — removed
✅ Education page links — real, working (YouTube videos + external orgs)
✅ HIPAA Notice page — real, complete
🔲 Website Privacy Policy — copy ready in `website-privacy-policy.md`, needs pasting in (see #2)
❌ Testimonials — mismatched review still live (see #3)
🔲 Doctor profiles — content ready in `doctor-profiles-fix.md`, needs pasting in (see #4)
👤 Framer branding + domain cutover — owner-handled by Fenil, not Pranav (see #1)

## 8. Content gap — prepared content not yet on the live site (found in this repo, `website-content/`)
This repo already contains a large library of written, SEO-structured content that is **not reflected on the live Framer build**:
- **Location pages** (`locations/`): Corona, Lake Elsinore, Riverside, Temecula, Murrieta, Menifee, Norco, Wildomar, Canyon Lake, Perris — none of these are live; the Framer nav has no location-specific pages at all.
- **Symptom pages** (`symptoms/`): chronic cough, wheezing, shortness of breath, snoring, daytime sleepiness, morning headaches, fatigue/breathing, chest tightness — none live.
- **Condition + location combos** (`corona/`, `lake-elsinore/`, `riverside/`, `inland-empire/`): e.g. `corona/asthma-doctor.md`, `lake-elsinore/sleep-study.md` — none live.
- **Insurance-specific pages** (`insurance/`): Blue Cross, Medi-Cal, Medicare, self-pay — live site only has one general insurance page.
- **Doctor research** (`Dr. Anoop.md`, the Maheshwari PDF): full bio, education (UCLA → St. George's University MD 1987 → Methodist Hospital Brooklyn residency → USC/Northshore fellowship), hospital affiliations (Riverside Community Hospital, Level I Trauma). **This directly fills the doctor-bio gap (#4)** — content exists, it just was never added to the Framer doctor profile page (which still shows "Working hours: 7 Hours" placeholder).
- `content-guidelines/` has a full style guide, schema templates, and a sitemap/navigation plan — worth checking whether the current Framer IA matches this plan or diverged from it.

**Action:** before writing new content, do a page-by-page reconciliation of this repo against the live Framer site and hand Pranav only what's missing/outdated, starting with the doctor bios (content already written, zero research needed) and the location/symptom pages (biggest unused SEO asset — these are the programmatic local-SEO pages the go-forward plan calls for).

## Next after launch
Once the above gate clears: publish the unused location/symptom/insurance pages from `website-content/` (fastest SEO win, content already written), content refresh cadence, link building/directory submissions, ongoing schema coverage, and the monthly SEO/AEO/leads report (GSC + GMB, GA4 pending setup).
