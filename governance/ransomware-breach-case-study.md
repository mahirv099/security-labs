# Case study: the 2024 Change Healthcare ransomware breach

An analysis of one of the most disruptive cyber incidents in U.S.
critical-infrastructure history — how a single missing control brought
down the payment backbone of American healthcare, and what frameworks
would have contained it. Built entirely from public reporting and
government sources, cited at the end.

## Why this incident

Change Healthcare is the clearinghouse that sits between healthcare
providers and payers; it processes roughly 40% of U.S. medical claims. A
ransomware attack on it in February 2024 didn't just hit one company — it
became a single point of failure for a whole sector, which is exactly why
it's worth studying. It touches every theme that matters in enterprise
security at once: identity hygiene, supply-chain risk, merger-and-
acquisition security debt, and the economics of extortion.

## What happened

| Date (2024) | Event |
|---|---|
| Feb 12 | Attackers log into an external Citrix remote-access portal using stolen credentials. The portal had **no multi-factor authentication**, so a username and password were enough. |
| Feb 12–20 | Nine-day dwell time: credential dumping, escalation to domain admin, lateral movement, and mapping of databases and backups. |
| Feb 17–20 | 4–6 TB of protected health information staged and exfiltrated to attacker-controlled storage. |
| Feb 21 | ALPHV/BlackCat ransomware deployed; shadow copies deleted, primary **and backup** environments encrypted. Change Healthcare pulls its network offline. |
| Mar 1 | A 350-BTC ransom (~$22M) is paid for a decryptor and a deletion promise. |
| Apr | The affiliate, cut out of the payout in an ALPHV "exit scam," re-extorts via RansomHub using the same stolen data. |

The breach exposed records of roughly **190 million people** — the largest
healthcare data breach in U.S. history — and cost UnitedHealth about
**$3 billion** in 2024 alone ($2.2B in direct response costs plus $867M in
business disruption, per its FY2024 10-K).

## Mapping the attack

The sequence maps cleanly onto the Cyber Kill Chain and MITRE ATT&CK:

| Kill Chain phase | ATT&CK technique | What the attacker did |
|---|---|---|
| Reconnaissance | Recon (TA0043) | Found internet-facing remote access; bought valid credentials from access brokers. |
| Delivery | Valid Accounts (T1078) | Authenticated to the un-MFA'd Citrix portal with stolen credentials. |
| Exploitation | External Remote Services (T1133) | Interactive access into the perimeter network, no secondary challenge. |
| Installation | Abuse Elevation Control (T1548) | Credential dumping; persistence via remote-access tools. |
| C2 / Discovery | Network Service Discovery (T1046) | Mapped domain controllers, data stores and backups. |
| Actions | Exfiltration (TA0010) / Encrypt for Impact (T1486) | Bulk PHI theft, then encryption of production and backup systems. |

## Why it worked — the failures

**Technical.** No MFA on an internet-facing portal (a baseline control
under NIST SP 800-63B). A flat internal network with no meaningful
micro-segmentation, so the perimeter foothold led straight to core
databases. And backups that shared administrative paths with production,
violating air-gap principles — which is why encryption took out recovery
too.

**Governance and process.** The Citrix portal was a legacy asset inherited
in a 2022 acquisition and never brought up to the parent company's own
security baseline. That's two failures: incomplete asset discovery (nobody
flagged the exposed server) and M&A security integration that left known
debt unremediated.

**Supply chain.** Because thousands of providers had wired Change
Healthcare's APIs and EDI gateways directly into their daily operations,
taking it offline instantly paralysed billing and prescriptions across the
sector — over 80% of U.S. pharmacies hit, and widespread provider
cash-flow crises.

## What would have changed the outcome

Run against the **NIST Cybersecurity Framework 2.0**, every function points
at a control that was missing:

- **Identify** — continuous asset discovery would have surfaced the
  unmanaged Citrix server; M&A assets catalogued and audited before
  joining production.
- **Protect** — phishing-resistant MFA (FIDO2/WebAuthn) on every remote
  entry point; micro-segmentation isolating remote access from databases.
- **Detect** — EDR and SIEM tuned to flag large exfiltration transfers
  over non-standard channels during the nine-day dwell.
- **Respond** — containment that revokes tokens and isolates subnets
  without having to shut an entire clearinghouse off.
- **Recover** — immutable, air-gapped backups in a separate administrative
  domain, so recovery doesn't depend on paying.

Underpinning all of it, **Zero Trust (NIST SP 800-207)** would have broken
the attack at the perimeter: verify every request explicitly, grant least
privilege so a remote session can't reach the whole database estate, and
assume breach so internal segmentation contains lateral movement. And
**supply-chain risk management** argues for operational redundancy —
secondary clearinghouses to route to — so no single vendor is a national
point of failure.

## Takeaways

1. **The cheapest control prevents the most expensive outcome.** MFA on
   one portal would likely have stopped a multi-billion-dollar incident.
2. **Mergers inherit risk, not just assets.** Legacy systems need auditing
   and remediation *before* they join the production network.
3. **Backups you can reach from production aren't backups.** Air-gapped,
   immutable recovery is what makes "don't pay the ransom" a real option.
4. **Criticality is a security property.** When one vendor underpins a
   sector, resilience and redundancy are security requirements, not
   nice-to-haves.

## Sources

Public reporting and government records, including CISA's
#StopRansomware: ALPHV BlackCat advisory, the U.S. Senate Finance
Committee and House Energy & Commerce hearings on the attack (May 2024),
the American Hospital Association's bulletin, CyberScoop's reporting, and
the NIST Cybersecurity Framework 2.0. Full links are kept with my working
notes; all figures above come from these public sources.
