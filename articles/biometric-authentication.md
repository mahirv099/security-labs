# Biometric authentication

Biometrics authenticate a person by something they *are* — a fingerprint,
a face, an iris, a voice — instead of something they know (a password) or
have (a token). It's convenient and hard to share, but it comes with
trade-offs that matter for how you deploy it.

## How it works

Enrolment captures a sample and reduces it to a **template** — a
mathematical representation of the distinguishing features, not the raw
image. At login, a fresh sample is captured, turned into a template, and
compared against the stored one. A match within a set threshold passes.

The threshold is the key design choice. Loosen it and you accept more
impostors (higher **false acceptance rate**); tighten it and you reject
more legitimate users (higher **false rejection rate**). The point where
the two are equal, the **equal error rate**, is the usual way to compare
systems — lower is better.

## Common modalities

- **Fingerprint** — cheap, fast, widely deployed. Defeated by lifted
  prints and some molds.
- **Face** — frictionless, but sensitive to lighting and spoofable with
  photos or masks unless liveness detection is used.
- **Iris** — very accurate and stable over time, but needs dedicated
  hardware.
- **Voice** — useful for phone channels, but affected by background noise
  and vulnerable to recordings and synthetic audio.

## Where biometrics fail

The hard problem is that a biometric is **not a secret and can't be
revoked**. If a password leaks, you change it. If your fingerprint
template leaks, you can't grow a new finger. This is why systems should
store templates, not raw biometrics, and protect them like any other
credential.

The other weakness is **presentation attacks** — spoofing the sensor with
a fake. Serious deployments add **liveness detection** (checking for a
pulse, depth, blink, or challenge-response) to tell a real finger or face
from a copy.

## Where it fits

Biometrics work best as **one factor in multi-factor authentication**, not
as a standalone replacement for everything else. The common and sensible
pattern is a device unlocked by a fingerprint or face, where the biometric
unlocks a strong cryptographic key held on the device — so the biometric
never leaves the device, and the thing actually proving identity to the
server is the key. That's how phone-based passkeys work, and it sidesteps
most of the "biometrics can't be revoked" problem: the revocable key does
the authenticating, the biometric just guards local access to it.

## Takeaway

Biometrics are a strong convenience factor and a weak secret. Treat the
template as sensitive data, add liveness detection against spoofing, and
use the biometric to unlock a revocable credential rather than as the
credential itself.
