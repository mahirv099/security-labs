# Incident Response Plan (template)

A general-purpose incident response plan for a fictional mid-sized company
("Northpeak Logistics"), structured on the **NIST SP 800-61** incident
handling lifecycle. It's a worked example of the kind of document a
security team maintains and runs during an incident — written to be
adapted, not to describe any real organisation.

---

## 1. Purpose and scope

This plan defines how Northpeak Logistics detects, responds to, and
recovers from information-security incidents. It applies to all company
systems, data, employees, and third parties with access to company
resources.

An **event** is any observable occurrence on a system or network. An
**incident** is an event that threatens the confidentiality, integrity, or
availability of company information or systems.

## 2. Roles and responsibilities

| Role | Responsibility |
|---|---|
| Incident Response Lead | Owns the response, declares incidents, coordinates the team, decides on escalation. |
| Security Analysts | Triage, investigation, containment and recovery actions. |
| IT / System Owners | Execute technical changes on their systems; provide access and context. |
| Communications / Legal | External notifications, regulatory reporting, legal exposure. |
| Executive Sponsor | Approves major decisions (e.g. taking production offline, engaging law enforcement). |

A single **on-call contact list** (names, phone, backup) is maintained
separately and reviewed quarterly.

## 3. Severity classification

| Level | Definition | Example | Target response |
|---|---|---|---|
| **SEV-1** | Critical business impact or confirmed data breach | Ransomware on production; PII exfiltration | Immediate, 24/7 |
| **SEV-2** | Significant impact, contained | Single compromised server; targeted phishing success | Within 1 hour |
| **SEV-3** | Limited impact | Malware on one endpoint, isolated | Within 1 business day |
| **SEV-4** | Minor / informational | Blocked attack, policy violation | Routine |

## 4. The response lifecycle (NIST SP 800-61)

### 4.1 Preparation
- Maintain an asset inventory, network diagram, and logging/EDR/SIEM
  coverage so an incident can actually be seen and scoped.
- Keep this plan, contact lists, and runbooks current; run tabletop
  exercises at least twice a year.
- Pre-authorise emergency actions (isolating a host, disabling an account)
  so responders aren't waiting on approvals mid-incident.

### 4.2 Detection and analysis
- Sources: SIEM alerts, EDR, user reports, threat intel, third-party
  notifications.
- Triage: confirm it's a real incident, assign a severity, open a ticket,
  and start a timestamped incident log (every action, who, when).
- Scope: identify affected systems, accounts, and data; preserve evidence
  (memory, disk images, logs) before changing anything.

### 4.3 Containment
- **Short-term:** isolate affected hosts/subnets, disable compromised
  accounts, revoke tokens — stop the spread without destroying evidence.
- **Long-term:** apply temporary fixes (patches, firewall rules) that let
  unaffected business continue while a clean rebuild is prepared.

### 4.4 Eradication
- Remove the root cause: malware, attacker persistence, created accounts,
  and the original entry vector (e.g. close the exposed service, enforce
  MFA).
- Rebuild compromised systems from known-good images rather than cleaning
  in place.

### 4.5 Recovery
- Restore systems from verified-clean backups, validate integrity, and
  return to production in a monitored, staged way.
- Heighten monitoring on affected systems for a defined period to catch
  reinfection or attacker return.

### 4.6 Post-incident
- Hold a lessons-learned review within two weeks: what happened, how it was
  handled, what to fix.
- Update controls, this plan, and runbooks with the findings. Track
  remediation items to closure.

## 5. Communication and notification
- Internal: who is told, and when, by severity.
- External: regulatory timelines (e.g. breach-notification obligations
  under applicable law), customer/partner notice, and law enforcement.
- One approved spokesperson; responders do not communicate externally.

## 6. Evidence handling
- Preserve originals; work on copies. Record a chain of custody (who held
  what, when). Hash evidence to prove integrity.

## 7. Maintenance
This plan is reviewed at least annually and after every SEV-1/SEV-2
incident. Tabletop exercises test it against realistic scenarios
(ransomware, credential theft, insider misuse).

---

*Fictional organisation; general template for demonstration. Adapt the
roles, timelines, and thresholds to a real environment before use.*
