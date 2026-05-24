# Research: sources/base-system/nftables/files/osf/pf.os

Source group: `group-004166-e5727be326d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/nftables/files/osf/pf.os`

**Purpose**
- Passive TCP SYN fingerprint database for OS detection (`pf.os` format from p0f lineage, imported in PF/OpenBSD/FreeBSD ecosystems).
- Encodes signature-to-label mappings (OS family/version/subtype/details) used to classify remote hosts from observed SYN packets.

**Important symbols/configuration**
- Core record format: `wwww:ttt:D:ss:OOO...:OS:Version:Subtype:Details`.
- Matching fields:
  - `wwww` window size (`*`, `%nnn`, `Snn`=MSS multiple, `Tnn`=MTU multiple).
  - `ttt` initial TTL (must be inferred, not copied raw from observed TTL).
  - `D` DF bit, `ss` SYN packet size.
  - `OOO` ordered TCP options.
- Option tokens: `N` (NOP), `Wnnn` (window scale), `Mnnn` (MSS), `S` (SACK OK), `T` (timestamp), `T0` (zero timestamp), `.` (no options).
- Classification prefixes:
  - `*OS` = suppress extra reporting (scanner/userland-like signatures).
  - `@OS` = approximate/generic family hit.
- File layout is intentionally ordered: specific/common signatures first, generic catch-alls near end.

**Dependencies**
- Depends on stable, unmodified SYN characteristics (TCP/IP stack behavior + network path effects).
- Operationally sensitive to middleboxes and normalization (`pf scrub`, NAT/firewalls), MTU/MSS changes, and host tuning.
- Curation workflow expects packet capture + path context (`tcpdump`, `traceroute`/`mtr`) per in-file guidance.

**Integration role**
- Serves as the signature corpus for nftables OS fingerprinting support (the `osf` data file shipped with nftables packaging in this repo path).
- Bridges packet-level traits to policy labels that rules can consume (directly or indirectly, depending on runtime configuration).

**Risks**
- Accuracy drift/staleness: database roots are old; some signatures are modernized, but many entries are legacy.
- False positives/ambiguity:
  - Overlapping signatures (notably Windows families, BSD/Mac overlaps).
  - Generic `@...` tail rules can mask specificity if ordering is changed.
- Environmental distortion:
  - TTL inference errors, MSS variability, normalization by transit/security devices.
- Known coverage gaps are documented in comments (unsupported quirks/option variants are commented out).

**Study notes**
- Treat comments as the authoritative maintenance policy: wildcard MSS by default, infer initial TTL carefully, keep option order literal.
- When extending, compare against existing family variants and avoid adding one-off host-tuned artifacts.
- Preserve signature ordering and keep broad/generic rules near the end to maintain performance and match quality.

