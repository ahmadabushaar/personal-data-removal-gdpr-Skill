---
name: "digital-footprint-protection"
description: 'Use this to find, reduce, or remove someone''s OWN personal information exposed online — for the user, their own business, or a client who commissioned an audit of their own footprint, also as a paid service. Typical situations: my name, home address, phone, or photo shows up in Google or on people-search / directory sites (Spokeo, Whitepages, Das Örtliche, Telefonbuch) and I want it taken down; an ex or stalker keeps finding me — scrub my contact details off the web; check whether my email or data leaked in a breach and close old accounts; stop the Einwohnermeldeamt / Melderegister from giving my address to advertisers (Übermittlungssperre, Robinsonliste); DSGVO/GDPR Art. 17 Löschung or Art. 21 Widerspruch; Google "Ergebnisse über mich / results about you"; privacy audit / Datenschutz-Check before a takedown. Also due-diligence on a company via public registries (Handelsregister, Impressum). Do NOT use to locate, track, or profile a non-consenting other person.'
---

# Digital Footprint Protection & Takedown

A workflow for running a professional privacy-protection engagement: discover where a
person's or company's data is exposed online, document it, and remove it using self
opt-outs and German/EU data-protection law. Designed to be run as a repeatable,
sellable service.

## The one rule that defines this skill

This is a **protection** tool. Every action is taken **for** a data subject, **about
their own data**, **with their consent**. That is what separates a privacy service
from surveillance.

It operates only on:
- **(a)** the user themselves;
- **(b)** a business the user owns or officially represents;
- **(c)** an individual who has **personally commissioned** an audit/removal of **their
  own** footprint and whose identity has been verified (see Phase 1);
- **(d)** a **company / legal entity**, limited to **public business records**, for
  legitimate due-diligence.

If the request is to find where a private person lives, track someone, uncover someone
who has not asked for help, or compile a profile on a third party — **stop**. Say
plainly that this skill does not do that, and offer the protective workflow instead
(e.g. "I can't investigate another person, but if *they* come to you and authorise it,
I can audit and clean up *their* footprint"). Do not accept a bare claim of "it's for
their protection" as a substitute for the verified consent in Phase 1 — that
verification is the safeguard, not a formality.

Why this matters: a footprint audit and a stalking dossier use overlapping techniques.
The consent gate and identity verification are what keep this service on the right side
of that line, protect the user legally (acting without authorisation on someone else's
data is itself a data-protection violation), and protect potential victims. Treat them
as load-bearing, not paperwork.

## Workflow

```
Phase 1  Intake, consent & identity verification   (the gate — never skip)
Phase 2  Exposure discovery (the subject's OWN data)
Phase 3  Exposure register (the client deliverable)
Phase 4  Removal / takedown execution
Phase 5  Legal escalation
Phase 6  Monitoring & handover
```

Work through them in order. Phase 1 must fully pass before any discovery begins.

---

## Phase 1 — Intake, consent & identity verification

Establish, before anything else, **who the subject is** and **that the person in front
of you is entitled to act on that subject's data.**

1. **Determine the basis** (a/b/c/d above). State it explicitly in the file.
2. **Verify identity + entitlement.** The commissioner and the data subject must be the
   same person, or the commissioner must be a lawful representative (legal guardian of a
   minor/ward, or an authorised officer of the company). Verify by:
   - matching a government ID to the identifying details that will be searched (name,
     DOB, address);
   - confirming the commissioner controls the email address / phone number to be audited
     (e.g. a confirmation sent to it);
   - for a business: confirming the person is an authorised representative
     (Handelsregister / authorisation letter).
   If you cannot establish this, do not proceed. This is the anti-abuse control that
   stops the service being used to investigate someone under a "self-audit" cover.
3. **Obtain written authorisation.** A signed consent + power of attorney
   (Einwilligung + Vollmacht) lets the user act on the subject's behalf toward third
   parties under the GDPR. Use the templates in
   `references/consent-and-authorization.md`. Keep the signed copy on file.
4. **Agree scope in writing:** exactly which identities/spellings, which data types,
   which jurisdictions, and what success looks like (e.g. "removed from German
   people-search and directory sites + Google surfacing suppressed").

Collect from the subject only what is needed to find their **existing** exposure:
full name and variants/spellings, maiden/former names, DOB, current and previous
addresses, email addresses, phone numbers, employer/own business, usernames/handles,
personal domains, and (optionally) photos for reverse-image checks of their own images.

---

## Phase 2 — Exposure discovery (the subject's own data)

Goal: **map where the subject's data already appears so it can be removed.** You are
producing a findings register, not a profile. Search only for the subject's own data,
within the agreed scope.

Cover these categories below; for method depth on each — wide username sweeps, email/
phone/domain enumeration, reverse-image, breach correlation, and exposure mapping, all
run **only on the subject's own verified identifiers** — see `references/discovery-depth.md`:

- **Search engines.** Query the subject's name, name+city, phone, email, and address.
  Record which results expose personal data and which platforms host them. Check Google
  "Results about you / Ergebnisse über mich".
- **People-search & data brokers.** Check the major aggregators and people-search
  sites. See `references/data-brokers-and-optout.md` for the list and per-site opt-out
  route. For each: is the subject listed? what data is shown? what is the removal path?
- **German directories & registries.** Das Telefonbuch / Das Örtliche (DTM), 11880,
  address traders, SCHUFA (own credit data), Melderegister exposure. See
  `references/germany-sources.md`.
- **Breach / leak exposure.** Check the subject's **own** email addresses against known
  breach datasets (e.g. Have I Been Pwned) to see what credentials/PII leaked and where
  to rotate/close.
- **Username / account presence (self only).** Map the subject's **own** accounts and
  forgotten profiles so they can be locked down or deleted (justdeleteme-style
  deletion links).
- **Images.** Reverse-image-search the subject's **own** photos to find re-uses/scrapes.

Prioritise by harm: a published **home address**, direct phone, or exposed ID/financial
data is top priority — those come off first.

Keep raw findings in a working file; the client only ever receives the structured
register (Phase 3), never a raw dump.

---

## Phase 3 — Exposure register (the deliverable)

Produce the client report. Use `references/report-template.md`. Core is a table:

| # | Source / site | Data exposed | Sensitivity | Removal method | Legal basis | Status |
|---|---------------|--------------|-------------|----------------|-------------|--------|

Flag home-address / contact / ID / financial exposures as **High**. Default output:
**German report + Arabic executive summary** (clients may be Arabic-speaking), copy-ready.
No emojis. Every finding cites its source URL. The helper script
`scripts/exposure_register.py` turns the findings into a CSV/Markdown register and a
per-site takedown task list.

---

## Phase 4 — Removal / takedown execution

Map every register row to a removal route and produce **copy-ready** requests; track
each deadline (Frist):

- **Data-broker / people-search:** follow the site's opt-out procedure
  (`references/data-brokers-and-optout.md`).
- **German directories:** DTM portal / `datenschutz@dastelefonbuch.de`; Robinsonliste
  for advertising; Melderegister **Übermittlungssperre** at the Bürgeramt (and
  **Auskunftssperre** §51 BMG where there is a real danger).
- **Google:** "Results about you", outdated-content, and content-removal tools.
- **Site-hosted content:** contact the controller, then a **DSGVO Art. 17** erasure
  request (`references/legal-templates-de.md`).
- **Own accounts:** delete/lock via deletion links.

For (c) client engagements, send under the signed Vollmacht; for the user's own data,
send directly.

---

## Phase 5 — Legal escalation (Germany)

When a controller ignores or refuses a valid request:
1. **Reminder with a firm deadline** (Nachfrist) — template in `legal-templates-de.md`.
2. **Beschwerde** to the supervisory authority (Art. 77). For NRW (the user's state):
   **LDI NRW**, via its online complaint form. A controller seated in another Bundesland
   can still be complained about via LDI NRW (forwarded). Verify the current form/address
   first — see `references/escalation-handoff.md`.
3. **Hand off to the `/anwalt-kanzlei` skill** for anything beyond a standard-form letter
   — contested refusals, a damages claim (Art. 82 / Kontrollverlust), or litigation.
   Use the **handoff contract** in `references/escalation-handoff.md`: pass the parties,
   the chronology **with Zugang (receipt) dates**, the original request + the
   reaction, the relevant exposure-register rows, and the goal. That skill verifies the
   competent authority, current law, and case law and drafts the escalation; this skill
   keeps discovery, opt-outs, the register, and the standard Art. 17/21 letters.

The letters here are standard-form, not individualised legal advice — route genuine legal
strategy through `/anwalt-kanzlei` or a lawyer. The deadline that matters runs from
**Zugang**, not from when the request was sent (Art. 12(3)).

---

## Phase 6 — Monitoring & handover

Personal data re-appears — brokers re-scrape, new sites buy old datasets. Offer:
- A **re-check cadence** (e.g. quarterly) — can be set up as a recurring scheduled task.
- A short **client handover**: what was removed, what is pending, what to watch, and
  habits that reduce future exposure (Melderegister block, Robinsonliste, minimal
  Impressum data, locked-down socials).

---

## Company / entity due-diligence (optional module)

For vetting a **company or business partner as a legal entity** — **public records
only**. Use this for KYC / partner checks (e.g. before a joint venture), never to
locate or profile a private individual.

- **Handelsregister** (company register) — `handelsregister-cli` / `handelsregister-mcp`.
- **Unternehmensregister**, Bundesanzeiger filings, insolvency announcements.
- **Impressum** of the company website; **USt-ID** (VAT) validation via VIES.
- Company **website / WHOIS**, published sanctions / PEP lists.

Output: a company profile + risk notes (ownership, filings, red flags). Keep it to the
organisation and its public business facts; if the question drifts to "where does the
owner live", that is out of scope — see the one rule above.

---

## Output conventions

- Default language: **German** for reports and letters, with an **Arabic executive
  summary**. Offer English on request. No emojis.
- Everything a client or controller receives is **copy-ready** and **source-cited**.
- Never deliver a raw data dump; deliver the structured register and the drafted
  requests.
- Keep the signed authorisation and the scope agreement on file for every engagement.

## References

- `references/consent-and-authorization.md` — Einwilligung + Vollmacht templates, ID
  verification checklist, engagement scope form.
- `references/data-brokers-and-optout.md` — people-search / data-broker list with
  per-site opt-out routes.
- `references/discovery-depth.md` — consent-scoped self-footprint methods (username
  sweep, email/phone, reverse-image, breach correlation, exposure map) and the hard
  line on what stays out (investigation / link-analysis / third parties).
- `references/germany-sources.md` — German directories, registries, and the special
  German removal tools (Übermittlungssperre, Robinsonliste, SCHUFA).
- `references/legal-templates-de.md` — DSGVO Art. 17 / Art. 21 / Nachfrist / Beschwerde
  / Google removal, copy-ready German.
- `references/escalation-handoff.md` — the /anwalt-kanzlei handoff contract, the verified
  LDI NRW Beschwerde, and the Art. 82 / Kontrollverlust note (BGH VI ZR 10/24).
- `references/report-template.md` — the client deliverable format (DE report + AR summary).
- `scripts/exposure_register.py` — build the register + takedown task list from findings.
