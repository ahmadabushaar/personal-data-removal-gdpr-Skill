# Data brokers & people-search opt-out routes

Use this in Phase 2 (check if the subject is listed) and Phase 4 (remove). Only ever
search for and remove the **subject's own** data, under the Phase-1 authorisation.

Opt-out URLs change often. Treat the links here as starting points and **verify the
current removal page** on each site before sending a client a procedure. The
machine-readable long tail (2,663 services, with German notes) is in the bundled
`justdeleteme` dataset and the public opt-out manuals cited at the bottom.

## How removal works, in order of effort

1. **Self-service opt-out form** on the broker's site (fastest; most US people-search).
2. **Email request citing GDPR Art. 17** (for EU-facing controllers / German sites).
3. **Suppression lists** (Robinsonliste for advertising; Melderegister block — see
   `germany-sources.md`).
4. **Search-engine de-indexing** (Google "Results about you" / removal) to cut the
   *surfacing* even while the source is being removed.
5. **Escalation** to the supervisory authority / `/anwalt-kanzlei` on refusal.

Removing the **source** is what counts; de-indexing only hides it. Do both.

## Major people-search / data brokers (verified opt-out entry points)

| Site | Region | Opt-out entry point | Method |
|------|--------|--------------------|--------|
| Acxiom | Global/US | acxiom.com/optout | Form |
| Oracle Data Cloud / LiveRamp | Global | provider privacy portal | Form/email |
| Spokeo | US | spokeo.com/optout | Form (URL of listing) |
| Whitepages | US | whitepages.com/suppression-requests | Form + phone verify |
| BeenVerified | US | beenverified.com/app/optout/search | Form |
| Intelius / PeopleConnect (Intelius, US Search, ZabaSearch, PeopleSmart) | US | suppression.peopleconnect.us | One account covers the group |
| FastPeopleSearch | US | fastpeoplesearch.com/removal | Form |
| ThatsThem | US | thatsthem.com/optout | Form |
| Spytox | US | spytox.com/opt_out | Form |
| PeekYou | US | peekyou.com (CCPA / do-not-sell) | Form |
| LocateFamily | Global (indexes EU) | locatefamily.com/removal2.html | Email/form |
| Truecaller | Global | truecaller.com/unlisting | Unlist + delete account |
| 192.com | UK | 192.com/c01/new-request | Form |
| Yasni | DE/Global | site contact / Art. 17 email | Email (Art. 17) |
| Das Telefonbuch / Das Örtliche | DE | see germany-sources.md | Portal / Art. 17 email |

For any site not listed, search "<site> opt out" or "<site> Daten löschen", or look it
up in the justdeleteme dataset (which also ranks difficulty: easy → impossible).

## Breach / leak exposure

- **Have I Been Pwned** (haveibeenpwned.com) — check the subject's own emails; shows
  which breaches exposed them → rotate passwords, close dead accounts.
- **Mozilla Monitor** (monitor.mozilla.org) — breach monitoring + a US broker-removal
  option.

## Account deletion (self)

- **JustDeleteMe** (justdeleteme.xyz) — A–Z direct deletion links with difficulty
  ratings; the bundled dataset is the same source.
- **JustGetMyData** (justgetmydata.com) — direct links to request your data (useful to
  see what a service holds before deleting).

## Commercial removal services (alternative / for scale)

Mention to clients as an option, or use their public opt-out guides as a checklist:
DeleteMe (joindeleteme.com), Incogni (incogni.com), EasyOptOuts (easyoptouts.com),
Optery (optery.com). These automate the US-broker long tail; for German sources the
manual GDPR route in `germany-sources.md` is usually needed anyway.

## Public opt-out manuals to mine for the long tail

- "DIY Opt-Out Manual 2026" — 400+ sites with difficulty, time, and exact steps
  (github.com/thumpersecure/opt-out-manual-2026).
- Big Ass Data Broker Opt-Out List (github.com/yaelwrites/Big-Ass-Data-Broker-Opt-Out-List).
- Privacy-Opt-Out (The-Osint-Toolbox) — curated self/commercial opt-out links.
