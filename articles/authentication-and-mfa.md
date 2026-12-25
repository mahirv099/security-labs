# Authentication factors and MFA

Authentication is proving you are who you claim to be. It's built from
three kinds of evidence — **factors** — and the strength of a system comes
from how many independent factors it combines and how hard each is to
steal.

## The three factors

- **Something you know** — a password, PIN, or answer. Cheap and universal,
  but reused, guessed, phished, and leaked constantly. Weak on its own.
- **Something you have** — a phone, a security key, a smart card. An
  attacker needs the physical thing (or control of it).
- **Something you are** — a biometric like a fingerprint or face. Convenient
  and hard to share, but not a secret and not revocable.

Location and behaviour are sometimes treated as extra signals, but the core
three are the ones that matter.

## Why multi-factor

Single-factor authentication fails to one stolen secret. **Multi-factor
authentication (MFA)** requires evidence from two different categories, so
a stolen password alone isn't enough — the attacker also needs the phone or
the key. MFA is the single highest-impact control most organisations can
add, because it breaks the most common attack: credential theft and reuse.

The reason it's worth stressing: a large share of major breaches trace back
to a valid stolen credential on a system that had no second factor. One
missing MFA configuration on one internet-facing portal has been the root
cause of incidents that cost billions.

## Not all MFA is equal

The second factor's strength varies a lot:

- **SMS one-time codes** — better than nothing, but phishable and
  vulnerable to SIM-swapping. The code can be relayed to a fake site in
  real time.
- **Authenticator app codes (TOTP)** — stronger than SMS, no SIM-swap risk,
  but still phishable: a user can be tricked into typing the code into a
  fake page.
- **Push approvals** — convenient, but vulnerable to "MFA fatigue," where an
  attacker spams prompts until the user taps approve. Number-matching helps.
- **Phishing-resistant: FIDO2 / WebAuthn (passkeys, security keys)** — the
  strongest. The credential is a cryptographic key bound to the real site's
  domain, so it simply won't authenticate to a look-alike phishing page.
  There's no code to type and nothing to relay.

## Takeaway

Use MFA everywhere, with no exceptions for "internal" or "legacy" systems —
those gaps are exactly where attackers get in. And where it matters, move
past SMS and typed codes to phishing-resistant FIDO2/WebAuthn, because the
goal isn't just a second factor, it's a second factor an attacker can't
phish out of the user.
