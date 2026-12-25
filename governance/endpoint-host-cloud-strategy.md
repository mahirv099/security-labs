# Endpoint, host, and cloud security strategy

A security strategy for a modern organization where the perimeter is gone.
Written as a proposal for a fictional 500-person company with a mostly mobile
workforce — people connecting from airports, hotels, and home networks
straight to cloud services, on laptops, phones, and tablets. When there's no
office network to sit behind, the endpoint *is* the perimeter.

## The problem

Traditional perimeter security — corporate firewalls, trusted local
subnets — assumes employees and systems live inside a network you control.
A travelling, cloud-first workforce breaks that assumption. The risks shift
to the devices themselves: data theft, unauthorized access, malware, device
loss, and host compromise, all happening off any network you own.

The strategy covers three host tiers: **laptops/workstations, mobile
devices, and cloud workloads.**

## 1. Laptops and workstations

Highest-risk tier — untrusted networks plus physical theft risk.

- **NGAV + EDR/XDR** (e.g. CrowdStrike Falcon, Microsoft Defender for
  Endpoint). Behavioral analysis catches fileless malware, zero-days, and
  ransomware at runtime instead of relying on static signatures; and lets
  analysts remotely isolate a compromised laptop from everything else.
- **Full-disk encryption** (BitLocker/FileVault) so a stolen laptop is bytes,
  not data.
- **Patch and configuration management** to keep the OS and apps current and
  hardened.
- **Least-privilege local accounts** — users don't run as local admin.

## 2. Mobile devices

- **MDM / UEM** to enforce policy: screen lock, encryption, remote wipe on
  loss, and separation of work and personal data.
- **App vetting and containerization** so corporate data lives in a managed
  space that can be wiped without touching personal data.
- **Conditional access** — a device must meet posture requirements before it
  reaches corporate resources.

## 3. Cloud workloads

- **CSPM / CWPP** to catch misconfiguration (the leading cause of cloud
  incidents) and protect running workloads.
- **Identity as the control plane** — strong IAM, least privilege, and
  phishing-resistant MFA on every account, because in the cloud the login
  *is* the perimeter.
- **Logging and monitoring** feeding a central SIEM so activity across
  endpoints and cloud is visible in one place.

## The thread tying it together: Zero Trust

None of these tiers trusts the network. Every device proves its health and
every request is authenticated and authorized before it reaches anything —
verify explicitly, least privilege, assume breach. See the
[Zero Trust article](../articles/zero-trust-architecture.md) for the model
this rests on.

## Takeaway

When the workforce is mobile and the systems are in the cloud, you secure the
endpoints and the identities, not the network. A layered strategy —
EDR/XDR on laptops, MDM on mobile, posture management in the cloud, and
strong identity across all of it — replaces the perimeter that no longer
exists.
