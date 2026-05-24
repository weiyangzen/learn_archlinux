# Research: sources/base-system/openssh-portable/moduli

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/openssh-portable/moduli`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/openssh-portable/moduli/chunk-9cc69b75124d-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/openssh-portable/moduli/chunk-9cc69b75124d-00002-of-00003_research.md` |
| 3 | 524288-766246 | `Docs/researches/chunks/sources/base-system/openssh-portable/moduli/chunk-9cc69b75124d-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9cc69b75124d-00001-of-00003`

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

### Chunk 2: `chunk-9cc69b75124d-00002-of-00003`

### `sources/base-system/openssh-portable/moduli` (chunk `00002-of-00003`)

**Purpose**
- This chunk is part of OpenSSH’s Diffie-Hellman moduli table used for DH group exchange (`diffie-hellman-group-exchange-*`).
- It is data-only (no executable logic): precomputed large prime candidates/groups.

**Important symbols / structure observed**
- Records follow the standard 7-field `moduli` layout:
  `timestamp type tests trials size generator modulus`
- Examples in this chunk show:
  - `type` mostly `2`
  - `tests` values like `6`
  - `trials` often `100`
  - `size` values include `6143` and `7679` (large groups)
  - `generator` values include `2` and `5`
  - very large hex `modulus` values
- Timestamps are concentrated around **2025-06-16 to 2025-06-18**.

**Dependencies**
- Consumed by OpenSSH runtime components that read `moduli` (sshd/ssh DH-GEX path).
- Cryptographic validity depends on OpenSSH’s big-number/crypto libraries; this file itself provides input parameters only.

**Integration role**
- Serves as a curated source of acceptable DH groups for negotiated key exchange.
- Acts as a security/performance tradeoff surface: larger sizes improve margin but increase CPU cost during handshake.

**Risks / concerns**
- Chunk begins mid-hex blob, so it is a partial view; line-boundary correctness cannot be fully verified here.
- Very large groups (`6143`, `7679`) can increase handshake latency/CPU.
- If weak/obsolete groups remain in full file, they can degrade negotiated security.
- Repetitive-looking long prefixes across entries may be normal in this data, but should be sanity-checked against full-file integrity/parsing.

**Study notes**
- Follow-up should validate full-file parsing and per-line field semantics across all chunks.
- Correlate this table with OpenSSH defaults/policies for DH-GEX enablement and minimum group size in config.
- For modern hardening, compare operational usage of DH-GEX vs ECDH/curve25519 in the surrounding OpenSSH config/docs.

### Chunk 3: `chunk-9cc69b75124d-00003-of-00003`

### `sources/base-system/openssh-portable/moduli` (CHUNK: `chunk-9cc69b75124d-00003-of-00003`)

- **Purpose (from observed content):** this is data, not code; it stores large hexadecimal DH moduli entries used by OpenSSH’s DH group-exchange path.
- **Chunk boundary note:** the chunk starts with a bare hex blob (no metadata fields), which indicates this view begins mid-line/mid-record.
- **Record shape seen repeatedly:** `YYYYMMDDHHMMSS type tests tries size generator modulus_hex`.
- **Important observed field patterns:** `type=2`, `tests=6`, `tries=100`, `generator` mostly `2` or `5`, and very large `size` values (`7679`, `8191`).
- **Content characteristics:** many extremely long modulus hex values; repeated prefixes across adjacent lines are common in this slice and may reflect generation/screening output style rather than exact duplicates.
- **Temporal metadata in this slice:** timestamps are around `2025-06-16` to `2025-06-20`, suggesting batch-generated/refreshed entries.
- **Dependencies/integration role:** consumed by `sshd` when DH-GEX is negotiated; parser behavior depends on strict line format and valid numeric fields.
- **Operational/security risks:** malformed/truncated lines can invalidate entries; accidental duplication lowers effective candidate diversity; very large groups can increase CPU cost during key exchange; reliance on DH-GEX fallback may be less preferred than modern KEX defaults.
- **Study notes:** treat this file as curated cryptographic inventory; validate with format checks (column count, numeric ranges, hex validity), then optionally deduplicate/age-audit by `(size, generator, modulus)` and timestamp.
