# Social engineering breach: Robinhood (2021)

Most of the case studies in this folder are about software or infrastructure
failing. This one is about a person. Robinhood had strong technical security
and was still breached — because the attacker never attacked the technology.
They attacked an employee. Built from public reporting.

## What happened

On November 3, 2021, Robinhood — a large commission-free retail trading
platform — was breached through **social engineering**, not a technical
exploit. There was no zero-day, no malware, no backdoor. The attacker phoned
a customer-support employee and, using **vishing (voice phishing) and
pretexting** — posing as an authorized internal figure working from a
pre-planned script — talked their way into support systems.

Once inside, they accessed customer data: email addresses for roughly five
million people, full names for about two million more, and more detailed
personal information for a smaller group of users. The attacker then
attempted to **extort** the company, demanding payment.

## Why it worked

The lesson Robinhood illustrates is uncomfortable: **you can invest heavily
in network and application security and still be compromised through one
human being.** Social engineering bypasses the whole technical stack by
targeting the people who operate it. A support representative with broad
access, trained to be helpful, is an attack surface — and "be helpful under
pressure from someone claiming authority" is exactly what pretexting
exploits.

## What reduces the risk

- **Least privilege on support tooling.** Support staff should reach only the
  data a given task needs, not bulk customer records. The blast radius of a
  tricked employee is set by what that employee can access.
- **Verification procedures for sensitive requests.** A call-back or
  out-of-band confirmation step for any request to grant access or change
  accounts, so a convincing voice isn't enough.
- **MFA and access controls on internal systems**, so stolen or
  social-engineered credentials alone don't open the door.
- **Security awareness training focused on pretexting and vishing**, with
  realistic simulations — the human layer needs patching too.
- **Monitoring for anomalous support-tool access** (bulk reads, off-hours
  activity) to catch misuse quickly.

## Takeaway

Technical controls defend the technology; they don't defend the people.
Robinhood is the reminder that social engineering is often the path of least
resistance, and that the defence is a mix of least privilege, verification
steps, and training — treating employees as a protected, monitored part of
the attack surface rather than assuming the perimeter holds.
