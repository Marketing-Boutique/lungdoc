---
product: lungdoc.us (Inland Pulmonary Specialists website)
owner: Fenil
updated: 2026-12-29
---

# Strategy — lungdoc.us

## Purpose

Launch and grow the website for Inland Pulmonary Specialists (IPS), a pulmonology and sleep-medicine clinic with offices in Corona and Lake Elsinore, CA. The site (built in Framer, staged at https://propitious-action-092959.framer.app/, target domain lungdoc.us) replaces an old WordPress site that is still live at the domain today. Goal: go live on a strict "fix everything first" gate, then run an ongoing SEO/AEO/content growth engine to drive organic visibility, phone clicks, and inbound patient leads.

## Positioning

A local-first medical practice site competing on trust and findability in the Inland Empire market (Corona, Lake Elsinore, Riverside, Temecula, Murrieta and surrounding cities) — not a national or general-health content play. Differentiation is accurate clinical content, real doctor credentials, and genuine patient testimonials, versus template-driven competitor sites.

## Users

- **Primary**: prospective patients in the Inland Empire searching for pulmonology/sleep-medicine care (symptoms like chronic cough, snoring, shortness of breath) or already referred and looking to confirm the practice/doctors before calling or texting.
- **Secondary**: existing patients needing a quick route to contact, patient portal, insurance info, or educational resources.
- **Internal**: Pranav (site builder/implementer), Aakanksha (tagged collaborator on launch fixes), Fenil (domain/branding owner, final approver).

## Key metrics

Both inbound leads and organic visibility matter, tracked together monthly:
- **Inbound leads**: phone clicks (currently via GA4 tel: click events — no dedicated tracked number yet), text/call CTAs, contact-form and education-form submissions.
- **Organic visibility**: Google Search Console (impressions, clicks, avg. position, query/page growth) and Google My Business (views, calls, direction requests, review velocity).
- **Data sources confirmed available now**: Google Search Console, Google My Business. **Pending**: GA4 install/confirmation, a dedicated call-tracking number (e.g. CallRail) for true phone-lead attribution.

## Tracks

1. **Launch gate (active, blocking everything else)** — fix all P0/P1 items from the Dec 15, 2026 launch review before going live. No partial launch.
2. **Content reconciliation (queued)** — reconcile the unused `website-content/` library (10 location pages, 8 symptom pages, insurance-specific pages, condition+location combos, doctor research) against what's actually live on Framer; ship the fastest-win pages first.
3. **Technical SEO audit (queued)** — run the `marketingskills` repo's `seo-audit`/`schema`/`ai-seo`/`site-architecture`/`competitor-profiling` skills against the full page set (only a partial manual schema/mobile check has been done so far).
4. **Monthly growth reporting (not started)** — stand up the GSC + GMB (+ GA4 once installed) monthly report once live, then move into ongoing content refresh and link-building/directory-submission work.
5. **Operational automation (not started)** — a scheduled run that pauses ~4hrs on hitting a session rate limit and resumes automatically, and hard-stops + notifies the user on a weekly limit so they can swap accounts and confirm resume.

## Current state (as of 2026-12-29)

- **Repo**: https://github.com/Marketing-Boutique/lungdoc (transferred from `codersboutique/lungdoc`). Local clone: `/root/lungdoc/lungdoc`.
  - `website-content/` — large unused content library (see Track 2).
  - `docs/launch-checklist.md` — full gap list against the Dec 15 launch review.
  - `docs/website-privacy-policy.md` — final copy, ready for Pranav to paste into `/privacy-policy`.
  - `docs/doctor-profiles-fix.md` — final copy for both doctor bio pages (Dr. Maheshwari complete; Dr. Lee verified via NPI registry, med school/residency pending one clinic follow-up).
- **ClickUp**: task `1gaw2qy8u3r` ("IPS lungdoc.us — End-to-end launch review fixes," list `901106210566`) is the live tracking task. Pranav assigned, Aakanksha tagged. Comments posted there link to the docs above.
- **marketingskills repo** (`coreyhaines31/marketingskills`) cloned locally for the Track 3 audit — not yet run against the full site.

### Still open, blocking launch (owned by Pranav/Aakanksha)
1. Paste privacy policy doc into `/privacy-policy` (one line needs clinic confirmation: where form submissions land internally).
2. Paste doctor profile content into both doctor bio pages.
3. Remove the mismatched "Dr. Charles Young" testimonial from the homepage; replace with real permissioned patient testimonials.

### Owned by Fenil (separate track, not blocking Pranav)
4. Domain cutover: lungdoc.us is registered and resolving via Cloudflare but still serves the old WordPress site — needs registrar/DNS access confirmation and a cutover plan.
5. Framer branding removal ("Made in Framer" badge + edit pencil, visible sitewide) — a Framer paid-plan setting.

### Not yet started (pick up here in a future session)
6. Full SEO audit pass (Track 3) — partial manual check found JSON-LD only on homepage + condition pages, missing on doctor/service pages, no `Physician` schema, no per-location `MedicalClinic` schema.
7. Content reconciliation (Track 2) — page-by-page comparison of `website-content/` against the live Framer site.
8. Monthly reporting setup (Track 4) — confirm/install GA4, evaluate a dedicated call-tracking number.
9. Post-launch content refresh cadence and ongoing link-building/directory-submission backlog.
10. Operational automation (Track 5) — not yet built.

## Boundaries

- No partial launch — the gate is "fix everything first," not a staged rollout of P0 vs. P1.
- Domain and Framer-branding work stays with Fenil; do not reassign or duplicate it to Pranav.
- Don't write new content for pages that already have unused, written content in `website-content/` — reconcile and reuse first.
- Client business content (checklists, privacy copy, doctor research) lives only in `Marketing-Boutique/lungdoc`, never in the public third-party `coreyhaines31/marketingskills` repo.

## Workflow rules

- Every future change to this repo goes on its own branch with a PR opened against `main` — no direct pushes to `main` going forward.
- ClickUp comments must use ClickUp's structured bold `attributes`, never literal markdown `**` asterisks.
