# Software supply chain risk: SolarWinds, Log4j, and MOVEit

Three incidents over three years made the same point: you can do everything
right inside your own walls and still be compromised through software you
trusted. SolarWinds was a poisoned vendor update; Log4j was a flaw in an
open-source library buried inside thousands of products; MOVEit was a
zero-day in a file-transfer tool exploited to breach thousands of
organizations at once. All three are supply chain attacks, and all are
governance problems as much as technical ones. Built from public reporting.

## SolarWinds (2020) — a poisoned update

SolarWinds Orion is a network-monitoring platform that, by design, runs with
deep privileges across an enterprise. A nation-state actor compromised
SolarWinds' **build pipeline** and inserted a backdoor (SUNBURST) into
signed, legitimate Orion updates. Customers installed the malware themselves,
because it arrived inside a trusted, validly-signed patch.

- **Reach:** ~18,000 organizations downloaded the trojanized update, including
  federal agencies and major enterprises.
- **The trust paradox:** the code executed inside secure segments precisely
  because it carried a valid vendor signature. The usual controls assumed a
  signed vendor update was safe.
- **Dwell:** the intrusion went undetected for months before discovery in
  late 2020, with email, source code, and network configuration exfiltrated.

**Lesson:** a signed update from a trusted vendor is not automatically safe.
Vendor software needs the same zero-trust assumptions as anything else —
isolation, least privilege, and segmentation so a compromised tool can't map
and own the whole estate.

## Log4j / Log4Shell (2021) — a flaw in a ubiquitous library

Apache Log4j is a free, extremely common Java logging library embedded in
countless applications and cloud services. The Log4Shell vulnerability
(CVE-2021-44228, CVSS **10.0**) allowed unauthenticated remote code execution
from a simple crafted string — something an attacker could paste into a
search box or chat field and have the server log, and execute.

- **Ubiquity:** Log4j sits nested inside thousands of products as a
  dependency, often several layers deep, so most organizations couldn't
  immediately tell whether they were affected.
- **Operational drain:** teams dropped normal work for weeks to find and
  patch it, while automated scanners probed the internet for vulnerable
  servers within hours of disclosure.
- **Long tail:** because the library is buried in nested dependencies, the
  risk persists for years as un-inventoried instances surface.

**Lesson:** you can't manage what you can't see. The core failure was
visibility — not knowing where the vulnerable code even ran.

## MOVEit (2023) — a zero-day in file-transfer software

MOVEit Transfer is managed file-transfer software used by enterprises and
governments to move sensitive data. In mid-2023 the Cl0p ransomware group
exploited a zero-day SQL-injection vulnerability (CVE-2023-34362) in MOVEit
to steal data directly from the systems of organizations running it.

- **Mass exploitation:** rather than ransom each victim's systems, the group
  used one flaw in one widely-used product to exfiltrate data from thousands
  of organizations — the breach count ran into the thousands of
  organizations and tens of millions of individuals, including firms that
  were hit only because *their* vendors used MOVEit (fourth-party exposure).
- **The pattern again:** a single trusted product, deeply embedded in data
  workflows, became one flaw that exposed everyone downstream — the same
  shape as SolarWinds and Log4j.

**Lesson:** your exposure isn't just your own software — it's your vendors'
software, and theirs. You need to know which third parties handle your data
and what they run.

## What they have in common — the governance takeaways

- **Perimeter defense isn't enough.** Both threats arrived through trusted,
  certified software. Firewalls don't stop a poisoned update or a flaw in a
  dependency.
- **Demand a Software Bill of Materials (SBOM).** You need a list of what
  components are inside the software you run, so that when the next Log4j
  lands you can answer "are we affected?" in hours, not weeks.
- **Keep a live asset inventory.** Continuous discovery of what software and
  dependencies exist is the foundation of every other control.
- **Patch agility.** Build the pipelines to push critical patches
  organization-wide fast, because the window between disclosure and mass
  exploitation is now hours.
- **Zero Trust and segmentation.** Assume trusted software can be hostile;
  isolate critical systems so a compromised component can't move laterally.
- **Treat it as a board-level risk.** Software supply chain exposure is a
  financial and fiduciary risk — forensic costs, downtime, regulatory
  penalties, insurance premiums — not just an IT ticket.

## Takeaway

Modern software is assembled from other people's code and other people's
updates. The organizations that handled SolarWinds and Log4j best weren't
the ones with the tallest firewall — they were the ones that knew what they
were running and could act on it fast.
