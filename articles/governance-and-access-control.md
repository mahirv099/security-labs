# Governance and access control: who gets in is a policy decision

Access control is usually taught as a technical topic — RBAC, MFA, SSO. But
who gets an account, what it can reach, and how it's protected are
*governance* decisions first, and technology second. This piece connects the
two: how governance and risk management actually drive the access controls a
SOC ends up running.

The reason it matters: attackers still mostly log in rather than break in.
Credential abuse shows up somewhere in a large share of breaches (Verizon's
DBIR has put it around **39%**). The accounts being abused exist because
someone decided to create them and protect them a certain way — a governance
decision.

## Governance vs risk management

- **Governance** answers *who decides and who answers for it.* It sets
  direction and risk appetite, approves policies and standards, assigns
  roles and accountability, and oversees results up to the board.
- **Risk management** answers *what could go wrong and what we do about it:*
  identify, assess (rate each risk by likelihood and impact), treat
  (mitigate, transfer, avoid or accept), and monitor.

Governance writes the rules; risk management decides where to spend the
effort.

## Where the frameworks put it

**NIST CSF 2.0** added **Govern** as the function at the centre, wrapping
Identify, Protect, Detect, Respond and Recover. Access control lives under
Protect as **PR.AA (Identity Management, Authentication and Access
Control)** — where access must be *defined in policy, managed, enforced and
reviewed*, using least privilege and separation of duties. The point of the
2.0 change is exactly this article's thesis: the technical control (PR.AA)
sits inside a governance function that decides and oversees it.

## The access-control basics it governs

- **Identification** (who are you) → **Authentication** (prove it) →
  **Authorization** (what can you do) → **Accountability** (what did you do).
- **Authentication factors:** something you know, have, or are; **MFA** =
  two or more different types. (More on this in
  [authentication and MFA](authentication-and-mfa.md) and
  [biometrics](biometric-authentication.md).)
- **Access-control models:** RBAC (by job role), ABAC (rules on device,
  location, time), DAC (owner decides).

## How governance turns into a control

The chain from decision to enforcement:

1. **Policy** — "all remote access requires MFA."
2. **Standard** — "admins use phishing-resistant MFA."
3. **Procedure** — joiner/mover/leaver steps, with approval.
4. **Technical control** — SSO, MFA, privileged-access tools.
5. **Review** — quarterly access reviews and audit evidence.

And who owns each part: the board sets risk appetite and approves policy; the
CISO writes policy and reports risk; data/system owners approve who gets
access; the IAM team builds and runs the controls.

## Access as a business risk

Framed on a likelihood/impact matrix, the common access risks are familiar:
a stolen password on remote access with no MFA; **privilege creep** (old
access kept after role changes); a **leaver's account left active**; shared
admin passwords; and **MFA fatigue** (push requests spammed until someone
approves). Governance sets the risk appetite — which of those squares the
organization will accept — and risk management treats the rest (MFA and
reviews to mitigate, cyber insurance to transfer, and so on).

### The case that ties it together

The 2024 Change Healthcare breach is the textbook example: the attackers
logged into a Citrix remote-access portal with stolen credentials, and **the
portal had no MFA** — even though company policy already required it. One
server never got the control the policy demanded; nine days later, ransomware
took claims and pharmacy systems down for weeks, with ~193 million people
affected. A policy only protects you if someone checks that it's actually
applied. (Full breakdown:
[ransomware breach case study](../governance/ransomware-breach-case-study.md).)

## Measuring whether it works

Governance closes the loop with metrics reported to leadership on a schedule:

- MFA coverage on remote and admin access — target 100%
- Time to remove a leaver's access — target same day
- Access reviews finished on time — every quarter
- Number of privileged accounts — as few as possible
- Accounts unused 90+ days — target zero
- Spikes in failed logins / MFA denials — all investigated

## Takeaways

1. Access control starts as a governance decision, before any technology.
2. Treat logins as a business risk, with an owner and a recorded decision.
3. A policy only protects you if someone checks that it's followed.
4. Measure access and report it, so leaders can see the gaps.
