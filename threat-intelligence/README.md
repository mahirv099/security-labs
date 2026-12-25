# Threat intelligence

Lab work on the threat-intel workflow: taking raw indicator data and threat reports and turning them into something usable for detection and investigation.

## What I did

- **Reputation data.** Worked with AlienVault OTX IP reputation data in Python: loaded it, built contingency tables of risk against reliability, and did exploratory analysis to see how the ratings are distributed rather than eyeballing raw rows.
- **MITRE ATT&CK Navigator.** Built and annotated ATT&CK layers, mapping techniques onto the matrix to visualise an actor's or a sample's behaviour. (I used this for real in my [SectopRAT investigation](https://github.com/mahirv099/sectoprat-threat-investigation).)
- **YARA.** Read and wrote YARA rules, including studying a generic-phishing email rule to understand how string and condition logic decides a match.
- **VERIS.** Coded a real incident from the VERIS Community Database in the VERIS WebApp, then compared my coding against a second version to see where two analysts classify the same incident differently.
- **IOC extraction.** Pulled IOCs (IPs, domains, hashes, CVEs) out of threat reports and compared a plain regex extractor against an LLM-based one, looking at what each catches and misses.
- **STIX.** Ran STIX 2.1 bundle validation, checking each object against the spec and against a profile, to understand how structured threat intel is kept consistent when it's shared between tools.

## Skills

Indicator analysis in Python (pandas), MITRE ATT&CK mapping, YARA rule logic, VERIS incident coding, IOC extraction, and STIX 2.1 structure and validation.
