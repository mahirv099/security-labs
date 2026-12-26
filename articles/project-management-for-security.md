# Project management for security projects

Security work ships as projects — a SIEM rollout, a new customer-facing
feature, a compliance program — and projects fail for management reasons as
often as technical ones: unclear scope, bad estimates, security bolted on at
the end. These are the project-management fundamentals I worked through and
then applied as the lead on a real team build (my
[ELK SIEM capstone](https://github.com/mahirv099/clinic-siem-elk)).

## Start with a charter: scope before building

Every project should open with a charter that fixes **what it is and what it
isn't**. The discipline that matters most is drawing the boundary
explicitly: for a proof-of-concept registration system, for example, that
means stating plainly "web only, not mobile," "no payment integration at
this stage," and exactly which data fields are in scope. A charter that
names the exclusions prevents the slow scope creep that sinks projects, and
it forces the security requirements to be decided up front rather than
discovered late.

## Estimate honestly: direct vs indirect costs

Estimation is where optimism does the damage. It helps to split costs into:

- **Direct costs** — traceable to this one project: the labor hours logged
  against it, materials and licenses bought only for it, a subcontractor or
  a piece of equipment the project specifically needs. If the project didn't
  exist, these costs wouldn't either.
- **Indirect costs** — shared overhead that the project uses but doesn't own
  outright.

Even on a project whose only real budget is **time** (as most student and
internal projects are), the same thinking applies: the scarce resource has
to be estimated and tracked, and the hardest constraint is often simply
coordinating when everyone is available.

## Build security in at the planning stage

The point most relevant to security: controls belong in the plan, not the
post-mortem. Planning a customer-facing system, the risks to raise *before*
a line is written include:

- **Authentication and account protection** against unauthorized access to
  customer accounts and personal data.
- **Capacity and rate-limiting** for predictable traffic surges, so a promo
  spike doesn't become an outage or an easy DoS.
- **Handling PII and payment data at scale** — the moment you store names,
  addresses and card details for many users, you inherit real compliance and
  breach obligations.
- **Single points of failure in operations** — one overloaded administrator
  responsible for critical configuration is a misconfiguration (and a
  bus-factor) risk.

Raising these at planning time is cheaper, by orders of magnitude, than
retrofitting them after launch.

## Close with lessons learned

Treat the end of a project as data for the next one. A short
**lessons-learned** review — what went well, what to improve, and a concrete
process change — turns one project's pain into the next project's head start,
especially when it's written down in a place the team actually revisits.
Reviewing a completed effort against its original **scope, schedule, and
cost** is the simplest honest scorecard: did we deliver what we said, on
time, within the resource we had?

## Takeaway

Good security projects aren't just well-engineered; they're well-run. Scope
it clearly, estimate the time honestly, design the controls in from the
start, and review it at the end. The technical skill is necessary but not
sufficient — delivery is what makes it real.
