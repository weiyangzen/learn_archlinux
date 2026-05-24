### CHUNK: `sources/base-system/openssh-portable/moduli` (bytes 0–262144)

**Purpose**
- Static data file of precomputed Diffie-Hellman moduli candidates used by OpenSSH-style DH group exchange workflows.
- Not executable code; it is a cryptographic parameter corpus.

**Important symbols / configuration in this chunk**
- Header format is explicit: `Time Type Tests Tries Size Generator Modulus`.
- Leading metadata tag: `# $OpenBSD: moduli,v 1.41 2025/10/11 23:39:14 dtucker Exp $`.
- Observed field patterns:
  - `Type` consistently `2`.
  - `Tests` consistently `6`.
  - `Tries` consistently `100`.
  - `Generator` mostly `2` or `5`.
  - `Size` values observed: `2047`, `3071`, `4095`, `6143`.
  - `Modulus` is large hex prime-like value per line.
- Timestamps in entries are mostly around `20250616...`.

**Dependencies**
- Consumed by OpenSSH components that load `moduli`-format DH groups (runtime parser/selection logic in SSH stack).
- Operational dependency on big-number/crypto routines in OpenSSH/OpenSSL-compatible layers (not shown here, inferred from file type).

**Integration role**
- Acts as an input dataset for selecting DH groups by size/quality metadata.
- In a base-system source tree, this file is part of shipped cryptographic defaults rather than generated at install time.

**Risks**
- If stale, policy drift risk: group sizes/selection defaults may lag current hardening standards.
- Data integrity risk: truncation/corruption of a single line can invalidate parsing or silently reduce usable groups.
- Compliance edge case: listed sizes are `N-1` style values (e.g., `2047`/`3071`/`4095`/`6143`), which can confuse audits expecting rounded labels (`2048/3072/4096/6144`).
- This is a partial chunk; final-line completeness and global duplication/coverage cannot be verified from this slice alone.

**Study notes**
- Treat as canonical structured text, not arbitrary hex dump.
- For follow-up analysis, compare:
  1. parser expectations for `Type/Tests/Tries`,
  2. min/max accepted group sizes in server config/runtime,
  3. whether packaged defaults filter out weaker/smaller groups at runtime.
