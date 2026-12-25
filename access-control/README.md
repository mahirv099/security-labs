# Access control and AAA

Lab work on authentication, authorization and accounting (AAA) for network
devices, and the access-control models behind it. Written as general
methodology from hands-on practice, with example values — not a specific
assignment.

## What I did

Configured AAA on Cisco routers so that device logins are checked against
a central **RADIUS** server instead of a shared local password, with a
local account kept as fallback for when the server is unreachable. Built
and tested the setup on a small routed topology (a router, a RADIUS
server and a client host on separate subnets), confirming that a good
credential is accepted, a bad one is rejected, and login still works via
the local account if the server is down.

## How AAA fits together

- **Authentication** — who you are (verified against RADIUS/TACACS+, or a
  local account).
- **Authorization** — what you're allowed to do once in (e.g. privilege
  level, which commands).
- **Accounting** — what you did (a log of sessions and commands, for
  audit).

## The configuration, in general terms

Enable AAA, point it at the server, define a method list that tries the
server first and falls back to local, then apply that list to the VTY
lines. Example (placeholder address and key — not real credentials):

```
aaa new-model
radius server AUTH
 address ipv4 192.0.2.10 auth-port 1645 acct-port 1646
 key <shared-secret>
aaa authentication login default group radius local
username localadmin secret <strong-password>
line vty 0 4
 login authentication default
```

The `local` keyword at the end of the method list is the important part:
without a fallback, an unreachable RADIUS server locks everyone out of
the device.

### RADIUS vs TACACS+

Both centralise AAA. RADIUS encrypts only the password and combines
authentication and authorization; TACACS+ encrypts the whole payload and
separates the three functions, which makes it the better fit for granular,
per-command authorization on network gear. Choosing between them is a
real design decision, not a default.

## Access-control models

The configuration above is the enforcement end of a broader idea — how you
decide who gets what:

- **DAC** — the resource owner sets permissions (classic file ACLs).
- **MAC** — a central policy and labels decide, owners can't override
  (high-security environments).
- **RBAC** — permissions attach to roles, users get roles; how most
  organisations actually run access at scale.
- **ABAC** — decisions from attributes (user, resource, context), the
  model behind most modern policy engines.

## Skills

Cisco AAA configuration, RADIUS and TACACS+, method lists with local
fallback, privilege levels, and the DAC/MAC/RBAC/ABAC models — the same
access-control thinking that underpins IAM and Zero Trust.
