# Network security

Lab work on seeing what's on a network, understanding how traffic can be intercepted, and hardening hosts.

## What I did

- **Packet capture and ARP spoofing.** Built a small Kali-and-Windows virtual network, watched normal ARP traffic in Wireshark, then ran a controlled ARP-spoofing demonstration to show how an attacker can put themselves in the middle and sniff traffic. Then identified the controls that reduce the risk: dynamic ARP inspection, static ARP entries, and encryption so intercepted traffic is useless.
- **Reconnaissance with Nmap.** Host discovery, service-version detection and OS fingerprinting, reading a scan to understand what a target exposes before deciding anything else.
- **NIC bonding on Linux.** Configured network-interface bonding on CentOS 10 with NetworkManager (`nmcli` and `.nmconnection` files) for an active-backup link, including loading the bonding kernel module persistently, now that the legacy network-scripts directory is gone.
- **Windows hardening.** Enumerated a Windows host first (running services, local users and groups, admin membership) and then hardened it, on the principle that you can't harden what you haven't inventoried.

## Skills

Wireshark, ARP and man-in-the-middle concepts and defences, Nmap scanning and fingerprinting, Linux NIC bonding with NetworkManager, and Windows enumeration and hardening.
