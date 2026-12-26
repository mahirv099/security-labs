# Incident response for a multi-tenant cloud platform

Incident response in a cloud SaaS environment isn't the same job as on a
network you own. This is an IR plan written for a fictional multi-tenant
cloud platform — a provider running many customers' data on shared
infrastructure — and it focuses on what cloud changes versus the general
[incident response plan](incident-response-plan.md) in this folder.

## What's different in the cloud

- **Shared responsibility model.** The cloud provider secures the underlying
  infrastructure; the platform secures what it builds and its customers'
  data on top. An IR plan has to be explicit about where its responsibility
  ends and the provider's begins, and how the two coordinate during an
  incident.
- **Multi-tenancy.** Many customers share the same infrastructure, so an
  incident in one tenant must be contained **without exposing or disrupting
  the others**. Tenant isolation is the central containment problem.
- **Ephemeral, API-driven infrastructure.** Systems are created and
  destroyed on demand, so evidence can vanish. Forensics has to capture
  volatile data fast and freeze provider-side logs before they roll off.

## Detection and classification

Cloud-relevant triggers include logins that bypass MFA, use of
reconnaissance tooling against the environment, and signs of staging inside
a customer tenant. When an analyst escalates a signal to an incident, it's
classified on three NIST dimensions — **functional impact** (how much
operation is affected), **information impact** (what data is exposed), and
**recoverability** (how hard and slow recovery will be) — which together set
the severity and the response pace.

## Triage and containment

1. **Preserve first.** Capture volatile RAM and freeze cloud-provider access
   logs before anything is torn down — in the cloud, the evidence is as
   ephemeral as the systems.
2. **Isolate the affected tenant**, not the whole platform — containment
   scoped so one customer's incident doesn't take down or expose the rest.
3. **Escalate out-of-band.** Reach the Incident Commander over a channel
   separate from the possibly-compromised environment.

## Team and governance

A cross-functional **Cyber Incident Response Team (CIRT)** bridges technical
containment with legal and operational governance. A single **Incident
Commander** coordinates; a **Technical/Forensic Lead** runs hands-on
containment and evidence handling; and legal/communications handle customer
and regulator obligations. Every function reports to the IC so the response
stays coordinated.

## Customer notification

Multi-tenancy complicates disclosure: a single incident may trigger
notification obligations to many customers at once, each with their own
contractual SLAs and each potentially subject to different regulators. The
plan has to know, in advance, who must be told and how fast.

## Takeaway

Cloud IR keeps the familiar lifecycle — detect, contain, eradicate, recover —
but the hard parts move: isolating one tenant without touching others,
capturing evidence before it evaporates, and coordinating across the shared
responsibility line. A generic on-prem plan doesn't cover those; a cloud
platform needs an IR plan built for them.
