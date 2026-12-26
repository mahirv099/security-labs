# Browser extension risks: when a trusted add-on turns malicious

Browser extensions run with deep access to everything you do in the browser,
and users install them freely. That makes them an easy, under-watched way
into an organization. A 2026 campaign — reported by The Hacker News from
research by the security firm Socket — is a clean illustration of why. This
is an analysis of what it did and what to do about it.

## The campaign

Socket found **19 browser extensions** (18 for Chrome, 1 for Edge), part of
a campaign they call *Superior*, carrying code to steal cryptocurrency,
passwords and online accounts. The attacker didn't start from scratch: they
**bought five working, legitimate extensions** from their owners and built 14
of their own, then waited until enough people had installed them.

## Three things that make this dangerous

1. **Good extensions are turned harmful through updates.** Once an extension
   had a user base, the attacker pushed a new version containing the
   malicious code. Because Chrome updates extensions **automatically by
   default**, users got the poisoned version without doing anything — Socket's
   researcher called this the single biggest risk. The most-installed one in
   the set, a right-click utility, had roughly **80,000 users**.

2. **The payload takes far more than cryptocurrency.** Once active, the code
   switched off **Content Security Policy** on every page and loaded extra
   modules onto targeted sites. Beyond wallet drainers, the ~16 modules
   included a keylogger for web forms, Facebook and LinkedIn account
   stealers, a browsing-history stealer, and a fake "browser update" that
   tricks the user into pasting a malicious command. Even an organization with
   no crypto exposure is squarely in scope.

3. **It ran for years and was hard to detect.** The campaign appears to have
   operated since early in its timeline, quietly, because a signed,
   auto-updating extension from the official store doesn't look like an
   attack.

## The through-line

This is a supply-chain problem wearing a browser's clothes: you vetted the
extension once, at install, and trusted it forever — but the thing you
trusted can be sold and silently changed under you. Same shape as a poisoned
software update, just on the endpoint.

## Recommendation

The highest-impact control is to **stop treating extension installation as a
user decision**:

- **Allowlist extensions** via browser enterprise policy (Chrome/Edge both
  support it) so only reviewed add-ons can run, and block silent sideloading.
- **Remove install freedom** for standard users; route requests through IT.
- **Inventory what's already installed** across the fleet — you can't manage
  what you can't see — and watch for extensions that suddenly request new
  permissions.
- **User awareness:** a legitimate "robot check" or update never asks you to
  paste a command; treat anything that does as an attack.

One policy change — controlling which extensions can run — closes off the
whole class of attack, at far less cost than cleaning up after credential and
session theft across the workforce.

## Source

Public reporting: The Hacker News coverage of Socket's research into the
*Superior* browser-extension campaign (2026).
