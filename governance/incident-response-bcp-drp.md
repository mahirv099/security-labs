# Incident Response, Business Continuity, and Disaster Recovery

These three plans get confused with each other, but they answer different
questions and kick in at different moments. Together they're how an
organization survives, keeps running through, and recovers from a serious
cyber event. The [IRP template](incident-response-plan.md) in this folder is
the IR half made concrete; this piece is how the three fit together.

## What each one is

**Incident Response (IR)** — the immediate technical response to an active
threat. Detect, analyze, contain, eradicate, recover, and preserve evidence.
IR deals with the attack itself: the ransomware outbreak, the intrusion, the
breach in progress. It answers *"what is happening and how do we stop it?"*

**Business Continuity Planning (BCP)** — keeping critical business
operations running during a disruption. It reaches past IT into processes,
staffing, communication, and supply chains. It answers *"how do we keep
serving customers while systems are down?"* — for a clinic, how patients
still get care while the systems are offline.

**Disaster Recovery Planning (DRP)** — a subset of BCP focused specifically
on restoring technical infrastructure, data, and systems after an outage. It
answers *"how do we rebuild and get back to normal?"*

## How they interrelate

They run in sequence and in parallel during a real event:

1. **IR fights the fire** — contains the threat and scopes the damage.
2. **BCP keeps the business alive** — activates workarounds so core
   operations continue while IT is impaired.
3. **DRP rebuilds** — restores systems and data to normal service.

An incident triggers IR; if the impact is big enough to disrupt operations,
BCP activates alongside it; and DRP runs to bring the technical environment
back. Skip any one and you get a predictable failure: strong IR with no BCP
means you stop the attacker but the business still grinds to a halt; good
BCP with weak DRP means you limp along on workarounds but never fully
recover.

## The two numbers that drive DRP

- **RTO (Recovery Time Objective)** — how long you can afford a system to be
  down before the impact is unacceptable. It sets how fast recovery must be.
- **RPO (Recovery Point Objective)** — how much data you can afford to lose,
  measured in time. An RPO of one hour means backups (or replication) must be
  no more than an hour apart.

RTO and RPO turn "we have backups" into concrete engineering requirements and
decide how much to invest in redundancy and replication.

## Why this matters

The incidents that become catastrophes usually aren't the ones with the most
sophisticated attacker — they're the ones where the organization had no plan
for operating while down and no tested way to recover. The
[Change Healthcare breach](ransomware-breach-case-study.md) is the textbook
case: the attack was stopped, but the lack of isolated, recoverable backups
and continuity options turned an incident into a sector-wide outage.

## Takeaway

IR stops the attack, BCP keeps the business running, DRP rebuilds the
systems. They're separate disciplines that only work as a set — and the time
to write and test all three is before you need them, not during.
