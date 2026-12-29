# lungdoc.us — Go-Live Gap Checklist

Compiled 2026-12-29. Site under review: https://propitious-action-092959.framer.app/ (target domain: lungdoc.us). Gate: fix everything below before launch.

## 1. Domain / branding status (researched 2026-12-29)
- `lungdoc.us` is **already registered and resolving** (Cloudflare-proxied, IPs confirmed via DNS).
- It currently serves an **old WordPress site** (default "twentythirteen" theme, barely configured — not the Webflow site referenced in ClickUp history, and not the new Framer build).
- RDAP/WHOIS lookup did not return registrar details from this environment (no `whois` client, public RDAP has no record for `.us`) — **registrar and DNS/Cloudflare account ownership still need to be confirmed with Pranav/whoever controls it.** This must be resolved before cutover: who holds the registrar login and the Cloudflare account that lungdoc.us is proxied through.
- Action: get Pranav (or whoever set up the domain) to confirm registrar + DNS access, then plan the cutover from the old WordPress site to the new Framer site.

## 2. Privacy Policy (still open)
`/privacy-policy` on the live Framer site is still the generic HIPAA-notice boilerplate reused as the "Privacy Policy" page — not a real website privacy policy. The actual HIPAA Notice of Privacy Practices page is separately done and correct (`/hipaa-notice-of-privacy-practices`).

**What Pranav needs to build instead, as a real website privacy policy covering:**
- What data the *website* collects (contact form fields, Education page lead-capture form, cookies/analytics, IP/device data)
- How it's stored/transmitted (confirm HIPAA-safe destination or BAA if PHI-adjacent fields are involved)
- Third-party tools in use (Framer hosting/forms, Google Analytics/Search Console, Google Sheets as the current form backend)
- User rights (access/delete requests), contact info, and a real effective date tied to this site (not copy-pasted from the HIPAA template)
- Link it distinctly from the HIPAA Notice (they serve different purposes and should not be the same document)

## 3. Testimonials (still open)
Homepage testimonial carousel still has a mismatched review: **"Dr. Charles Young new location... 1157 Grand Blvd"** — references a doctor not on staff (only Dr. Maheshwari and Dr. Lee are listed). Raw/unverified Google reviews are still used sitewide.
- Action: remove the Dr. Charles Young review immediately; request verified, permissioned testimonials from actual IPS patients, or curate only confirmed-accurate existing reviews.

## 4. Doctor profiles (still open)
- Dr. Maheshwari's bio page still shows the placeholder **"Working hours: 7 Hours"** and is missing education, board certifications, and languages spoken.
- Dr. Lee's profile needs the same check/completion.
- Action: request real bio content (education, board certs, languages, years in practice detail beyond the number) from the clinic for both doctors.

## 5. Framer branding (still open)
"Made in Framer" badge and the edit-content pencil icon are visible on every page checked. Must be removed before launch (this is a Framer paid-plan setting, not a content fix).

## 6. Minor / fast-follow
- Contact form "Reason for Visit" field defaults to "New Patient - General Pulmonary" instead of "Select…" — should default to no selection.
- Facebook footer icon — confirm it points to the actual IPS Facebook Page, not a generic link.

## 7. Technical SEO check (this audit, 2026-12-29)
- **Mobile-friendly:** viewport meta tag present and correct (`width=device-width`) — OK.
- **Schema/JSON-LD:** Homepage has one `MedicalBusiness` schema block (name, both addresses, phone, medical specialties, services) — good baseline, but:
  - Only the homepage carries it; inner pages checked (`/doctors`, `/services/cpap-setup`) have **no JSON-LD** at all. Condition pages (`/conditions/lung-nodule`) do carry one.
  - Missing `Physician`/`Person` schema for each doctor, no `AggregateRating`/`Review` schema tied to the (to-be-curated) testimonials, no per-location `MedicalClinic` schema distinguishing Corona vs. Lake Elsinore hours.
  - Action for Pranav/dev: add `Physician` schema on doctor bio pages, split `MedicalBusiness` into per-location entries with correct hours, and carry the schema block onto every page via template, not ad hoc per page.
- Full `seo-audit`/`ai-seo`/`schema` skill pass from the `marketingskills` repo against the rest of the page set (service pages, blog, about) is still pending — queued as the next step before go-live sign-off.

## 8. Status summary (what's confirmed fixed, from live-site check 2026-12-29)
✅ Imagery (lung nodule, pulmonary hypertension, LDCT/screening) — correct
✅ Text/Call contact numbers — correct everywhere checked
✅ Contact form DOB + insurance ID fields — removed
✅ Education page links — real, working (YouTube videos + external orgs)
✅ HIPAA Notice page — real, complete
❌ Website Privacy Policy — still generic template (see #2)
❌ Testimonials — mismatched review still live (see #3)
❌ Doctor profiles — incomplete (see #4)
❌ Framer branding — still visible (see #5)
❌ Domain cutover — lungdoc.us points to old WordPress site, not this build (see #1)

## 9. Content gap — prepared content not yet on the live site (found in this repo, `website-content/`)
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
