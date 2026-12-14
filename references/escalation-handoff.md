# Phase-5 escalation & the /anwalt-kanzlei handoff

When a controller ignores or refuses a valid Art. 17 request, the engagement leaves
"privacy ops" and becomes a legal matter. This file defines the clean handoff to the
`anwalt-kanzlei` skill and provides the verified escalation building blocks.

The legal specifics below were verified (German authorities + case law change often).
Re-verify the authority's submission channel and any cited ruling before a letter goes
out — `anwalt-kanzlei` does this by its own golden rules; do not skip it.

## The handoff contract (what to pass to /anwalt-kanzlei)

Invoke `/anwalt-kanzlei` and hand it a structured package so it can go straight to a
verified letter instead of re-interviewing:

1. **Parteien:** data subject (+ basis/Vollmacht reference) and the controller(s).
2. **Chronologie mit Zugangsdaten:** when each Art. 17 request was *sent* and, crucially,
   the **Zugang** (receipt) date — the one-month deadline (Art. 12(3)) runs from receipt,
   not from the send date.
3. **Was wurde verlangt:** the exact erasure scope, with the original request attached.
4. **Reaktion:** ignored (Untätigkeit) or refused (with the refusal text).
5. **Exposure register rows** for the affected findings (data type, URL, sensitivity).
6. **Ziel:** Beschwerde only, or Beschwerde + civil claim (Unterlassung / Art. 82).

`anwalt-kanzlei` will then verify the competent authority + current law + case law and
draft the escalation. Keep the `digital-footprint-protection` role (discovery, opt-outs,
register, standard-form Art. 17/21 letters); let `anwalt-kanzlei` own the litigation-grade
work.

## Competent authority (verified)

- **Private companies / data brokers / directories in NRW → LDI NRW**
  (Landesbeauftragte für Datenschutz und Informationsfreiheit NRW).
  Complaint via the **online form**: `https://ldi-extern.nrw.de/lip/formlinks/beschwerde`
  (encrypted; they advise contacting the controller's DPO first). General contact:
  `https://www.ldi.nrw.de/kontakt`. Legal basis: **Art. 77 DSGVO**.
- **Controller seated in another Bundesland:** you may still file with LDI NRW; it is
  forwarded to the competent authority (Art. 77). (A credit bureau like SCHUFA sits in
  Hessen → HBDI, but filing via LDI NRW and letting it forward is fine.)
- **Federal bodies / telecoms & post → BfDI.**
- Re-verify the form URL and address before sending — these pages move.

## Verified building block — Beschwerde to LDI NRW (copy-ready)

```
An: Landesbeauftragte für Datenschutz und Informationsfreiheit NRW (LDI NRW)
    – via Online-Beschwerdeformular –

Betreff: Beschwerde nach Art. 77 DSGVO gegen [Verantwortlicher], wegen Nichtbefolgung
         eines Löschantrags nach Art. 17 DSGVO

Sehr geehrte Damen und Herren,

hiermit lege ich Beschwerde gemäß Art. 77 DSGVO gegen
[Name/Anschrift des Verantwortlichen] ein.

Sachverhalt:
- Am [Datum] habe ich die Löschung meiner bei dem Verantwortlichen verarbeiteten
  personenbezogenen Daten nach Art. 17 DSGVO verlangt (Anlage 1). Zugang beim
  Verantwortlichen: [Datum].
- Betroffen sind insbesondere: [Datenarten / URL der Veröffentlichung].
- Die Monatsfrist des Art. 12 Abs. 3 DSGVO ist am [Datum] abgelaufen. Eine Löschung
  bzw. eine fristgerechte Rückmeldung ist [nicht erfolgt / mit folgender Begründung
  abgelehnt worden: ...], Anlage 2.

Ich sehe hierin einen Verstoß gegen Art. 17 i. V. m. Art. 12 Abs. 3 DSGVO und bitte
um aufsichtsbehördliche Prüfung und Veranlassung der gebotenen Maßnahmen.

Anlagen: (1) Löschantrag nebst Zugangsnachweis, (2) Antwort/Ablehnung bzw. Nachweis
der Untätigkeit, (3) Vollmacht der betroffenen Person [falls im Auftrag].

Mit freundlichen Grüßen
[Name, Anschrift]
```

## Civil escalation — immaterieller Schadensersatz (Art. 82 DSGVO)

A client whose data was unlawfully kept exposed may have a damages claim. Current German
case law has lowered the bar:

- **BGH, Urteil vom 18.11.2024, Az. VI ZR 10/24** (Facebook-Scraping, Leitentscheidung):
  the **mere loss of control (Kontrollverlust)** over one's personal data due to a DSGVO
  breach is a compensable **immaterieller Schaden** under Art. 82(1) — no proof of further
  psychological harm or misuse required. The BGH treated **~100 €** as an orientation
  value for the loss of control alone, with more possible on showing additional distress.
  (ECLI:DE:BGH:2024:181124UVIZR10.24.0.)

Use this as leverage in the Nachfrist/escalation, but be honest about
**Wirtschaftlichkeit**: individual amounts are small, the loser pays costs (§ 91 ZPO),
and only Landgericht (> 5.000 €) carries Anwaltszwang — small claims go to the
Amtsgericht. For anything beyond a standard-form letter (quantifying the claim, filing,
strategy), that is `anwalt-kanzlei`'s / a lawyer's call, not this skill's.

## Deadlines

- Controller response to Art. 17: **1 month** from **Zugang** (Art. 12(3)); +2 months
  possible for complexity, with notice.
- After the deadline → Nachfrist (~14 days) → Beschwerde (Art. 77) and/or civil claim.
- Art. 77 complaints: no hard statutory deadline, but file promptly while evidence is fresh.
