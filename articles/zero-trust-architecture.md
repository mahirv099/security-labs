# Zero Trust Architecture

The old security model was a hard perimeter around a soft interior: get
past the firewall or onto the VPN and you were "inside," and inside was
trusted. That model fails the moment an attacker gets a foothold — one set
of stolen credentials and they can move freely. Zero Trust throws out the
idea of a trusted interior.

## The principle

**Never trust, always verify.** No request is trusted because of where it
came from. Every access to every resource is authenticated, authorized,
and checked against policy — whether it originates from the corporate
network, a coffee shop, or a data center. NIST formalizes this in
SP 800-207.

Three ideas carry most of the weight:

- **Verify explicitly.** Decide access from everything you know at that
  moment: user identity, device health, location, the resource being
  requested, and the sensitivity of the action. Not just "they have a
  valid session."
- **Least privilege.** Grant the minimum access needed, for the minimum
  time. A user or service gets exactly the resources its role requires and
  nothing adjacent, so a compromise stays small.
- **Assume breach.** Design as if an attacker is already inside. Segment
  the network, encrypt traffic internally, and log everything, so a
  foothold can't quietly become full control.

## What it looks like in practice

- **Strong identity** as the real perimeter: phishing-resistant MFA, and
  device posture checks so an unmanaged or unpatched device gets limited or
  no access.
- **Micro-segmentation** so systems can't freely reach each other.
  Reaching a database should require an explicit, authorized path — not
  just being on the same subnet.
- **Per-request authorization** through a policy engine that makes a fresh
  decision each time, instead of a one-time login that grants broad
  standing access.
- **Continuous monitoring** feeding those decisions, so access can be
  narrowed or revoked when something looks wrong.

## Why it matters

Most large breaches share a shape: initial access through one weak point,
then lateral movement across a flat, trusting internal network to reach the
valuable data. Zero Trust attacks that shape directly. It won't stop the
first foothold, but it's built to keep that foothold from turning into a
full compromise — which, in a real incident, is the difference between an
alert and a catastrophe.

## Takeaway

Zero Trust isn't a product you buy; it's an architecture you move toward.
Start with strong identity and MFA, cut standing privilege, segment the
network, and make authorization a per-request decision. The goal is simple:
no part of the system trusts another just because it's "inside."
