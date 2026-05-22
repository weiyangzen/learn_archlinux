# Research: `sources/base-system/bluez/tools/parser/tcpip.c`

## Purpose
Provides lightweight ARP and IP packet pretty-printing utilities for payloads tunneled through Bluetooth profiles (for example PAN/BNEP flows), then delegates remaining bytes to raw dump.

## Important Symbols / Config
- `arp_dump(...)`: prints source/target MAC+IPv4 info using `struct ether_arp` and `getnameinfo`.
- `ip_dump(...)`: handles IPv4 and IPv6 headers, prints src/dst addresses and basic next-protocol label (`TCP/UDP/ICMP/ICMPv6`).
- Uses parser indentation and raw dump for payload remainder.

## Dependencies
- System networking headers: Ethernet, IPv4/IPv6, ARP, socket address conversion, `getnameinfo`.
- Internal: `parser.h`.

## Integration Role
- Utility decoder called by higher-level protocol parsers when encapsulated network payload is detected.
- Keeps TCP/UDP payload parsing generic by emitting raw payload after minimal L3 interpretation.

## Risks / Edge Cases
- No explicit length guard before casting headers; truncated frames can produce unsafe reads.
- Only basic protocol identification; no transport-header parsing beyond labeling.
- `raw_dump` after ARP/IP can emit noisy payload for malformed captures.

## Study Notes
- This module is intentionally shallow: endpoint visibility first, deep packet decode out of scope.
- IPv6 branch uses `ip6_hdr` and next-header field directly.
