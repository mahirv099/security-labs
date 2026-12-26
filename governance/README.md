# Security governance and incident response

The policy and governance side of security work: analysing how a major
breach happened and what frameworks would have stopped it, and writing the
kind of planning documents an organisation actually runs on.

## What's here

- **[Ransomware breach case study](ransomware-breach-case-study.md)** — a
  full analysis of the 2024 Change Healthcare / ALPHV ransomware incident:
  attack timeline, MITRE ATT&CK and Cyber Kill Chain mapping, the
  technical and governance failures behind it, and how NIST CSF 2.0, Zero
  Trust and supply-chain risk management would have changed the outcome.
  Built from public reporting and government sources (all cited).

- **[Incident Response Plan (template)](incident-response-plan.md)** — a
  general-purpose IRP for a fictional company, structured on the NIST
  SP 800-61 lifecycle. The kind of document a security team keeps on the
  shelf and runs when something goes wrong.

- **[Software supply chain risk: SolarWinds, Log4j, and MOVEit](supply-chain-attacks-solarwinds-log4j.md)**
  — how three public incidents compromised organizations through trusted
  software, and the governance controls (SBOM, asset visibility, patch
  agility, Zero Trust) that address them.

- **[Incident Response, BCP, and DRP](incident-response-bcp-drp.md)** — how
  the three plans differ, how they work together during an incident, and the
  RTO/RPO numbers that drive recovery.

- **[Incident communication plan](incident-communication-plan.md)** — the
  communication side of a breach: who you tell, what you say, and when,
  across the before / during / after phases, including regulators and
  litigation.

- **[Social engineering breach: Robinhood (2021)](social-engineering-breach-robinhood.md)**
  — how strong technical security was bypassed by vishing a support
  employee, and the controls (least privilege, verification, awareness
  training) that address the human attack surface.

- **[Incident response for a multi-tenant cloud platform](cloud-incident-response.md)**
  — how cloud IR differs: shared responsibility, tenant isolation, evidence
  capture in ephemeral environments, and notification across many tenants.

- **[Endpoint, host, and cloud security strategy](endpoint-host-cloud-strategy.md)**
  — a layered protection strategy for a mobile, cloud-first workforce where
  the endpoint and the identity are the perimeter.

## The point

Technical skill stops attacks; governance decides whether an organisation
survives one. These two pieces are the two halves of that: reading a real
failure and knowing the frameworks cold, and being able to write the plan
that turns those frameworks into something a team can follow at 3am.

## Frameworks and concepts

NIST Cybersecurity Framework 2.0 · NIST SP 800-61 (incident handling) ·
NIST SP 800-207 (Zero Trust) · MITRE ATT&CK · Cyber Kill Chain ·
Defense-in-Depth · Cyber Supply Chain Risk Management (C-SCRM) · HIPAA
Security Rule.

**Mahir Vahora** · [github.com/mahirv099](https://github.com/mahirv099)
