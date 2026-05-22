# Chunk Research Report

- Source: `sources/base-system/cryptsetup/docs/on-disk-format-luks2.pdf`
- Chunk: `chunk-87752dd39c6c-00001-of-00002`
- Byte range analyzed: `0-262144`
- PDF size (for scope context): `373682` bytes
- Method: byte-range-only parsing of PDF objects/streams in this chunk; decompressed Flate streams where possible.

## Scope and Confidence

This chunk contains the PDF header, many compressed content streams, and a large amount of extractable document text, including the title page, intro/design/security goals, binary-header definition, references, glossary, and sections up through OPAL extension material. Because the input is a partial byte slice, some extracted stream text is fragmented and some objects are only partially represented.

## Visible APIs / Interfaces

## 1) On-disk binary header API (C struct-level contract)

The chunk includes the documented C layout for `struct luks2_hdr_disk` and related constants:

- Magic constants:
  - `MAGIC_1ST = "LUKS\xBA\xBE"` (primary)
  - `MAGIC_2ND = "SKUL\xBA\xBE"` (secondary)
- Length constants (visible):
  - `MAGIC_L = 6`
  - `UUID_L = 40`
  - `LABEL_L = 48`
  - `SALT_L = 64`
  - `CSUM_ALG_L = 32`
  - `CSUM_L = 64`
- Binary-header type notes:
  - Integers are big-endian.
  - Header structure must be exactly 4096 bytes.
  - Primary header must be at sector 0.
  - Secondary header starts after primary JSON area and must use fixed offset classes.

Visible struct fields and semantics:

- `char magic[MAGIC_L]`
- `uint16_t version` (must be `2`)
- `uint64_t hdr_size` (binary + JSON area size)
- `uint64_t seqid` (monotonic update counter)
- `char label[LABEL_L]`
- `char csum_alg[CSUM_ALG_L]` (default shown as `sha256`)
- `uint8_t salt[SALT_L]`
- `char uuid[UUID_L]`
- `char subsystem[LABEL_L]`
- `uint64_t hdr_offset`
- `char _padding[184]` (zeroed)
- `uint8_t csum[CSUM_L]`
- `char _padding4096[7*512]` (zeroed)

Validation semantics surfaced in chunk text:

- `hdr_offset` must match physical placement; mismatch => header considered misplaced/invalid.
- `csum` covers binary header plus following JSON area with checksum field zeroed.
- If `csum_alg` output is shorter than `csum` field, remainder must be zero.
- Remaining padding bytes must be zero.

## 2) JSON metadata model (schema-level API)

The chunk repeatedly documents JSON-centric metadata as the non-binary extensibility interface:

- LUKS2 metadata is intentionally stored in JSON for forward-compatible extension.
- Token objects are first-class metadata and can be assigned to keyslots.
- Keyslots can be priority-tagged and can include "unbound" keys (not tied to encrypted segment).
- Segment types and extension objects are present (including reencryption and OPAL-related segment types).

Visible segment/type names and related schema terms (from extracted text):

- `crypt`
- `hw-opal`
- `hw-opal-crypt`
- Reencryption resilience area kinds including:
  - `none`
  - `journal`
  - `checksum`
  - `datashift`
  - `datashift-journal`
  - `datashift-checksum`

## 3) Operational CLI/API references

The chunk text references cryptsetup operations and options (interface-level behavior):

- Create new device as LUKS2: `cryptsetup format --type luks2 <device>`
- Backup/restore commands named in notes:
  - `luksHeaderBackup`
  - `luksHeaderRestore`

## 4) Activation/config tags

The text states header stores persistent flags used during activation (e.g., TRIM-related behavior) intended to reduce dependence on external `/etc/crypttab` flags.

## Visible Data / Configuration Contracts

## 1) Layout and redundancy contracts

- Primary + secondary copies for binary+JSON metadata areas.
- Keyslot binary area is not duplicated (security rationale), and is allocated in higher offsets.
- Binary header atomicity target: single-sector write behavior (4096-byte header size; only part used for core fields).

## 2) Secondary-header fixed offset table

Visible allowed offsets and resulting JSON area sizes include:

- `0x004000` (16384) -> 12 KiB JSON
- `0x008000` (32768) -> 28 KiB JSON
- `0x010000` (65536) -> 60 KiB JSON
- `0x020000` (131072) -> 124 KiB JSON
- `0x040000` (262144) -> 252 KiB JSON
- `0x080000` (524288) -> 508 KiB JSON
- `0x100000` (1048576) -> 1020 KiB JSON
- `0x200000` (2097152) -> 2044 KiB JSON
- `0x400000` (4194304) -> 4092 KiB JSON

## 3) Compatibility and identity contracts

- LUKS1-compatible placement for selected fields (magic/UUID alignment intent).
- LUKS2 version marker expected as `2`.
- `label` and `subsystem` documented as optional identity labels.

## 4) Security model statements (config implications)

- Confidentiality is primary goal; metadata availability under random corruption is secondary goal.
- No strong anti-tamper guarantee from metadata checksum/redundancy alone.
- Detached header supported (can store metadata separate from ciphertext device).
- Explicit statement that LUKS2 is not for plausible deniability.

## Control Flow / State Machines Observed

## 1) Header selection / recovery flow

Documented behavior in chunk implies:

1. Read both primary and secondary headers.
2. Validate placement/checksum/format constraints.
3. Compare `seqid` values.
4. Prefer newer valid header for recovery/use.

## 2) Update flow semantics

- `seqid` must increase on new header update.
- Salt regeneration is required on header repair, but not regular updates.
- Checksum recomputation includes binary+JSON area.

## 3) Reencryption flow (explicit step sequence appears in chunk)

A repeated-step workflow is visible:

1. Prepare JSON metadata (`in-reencryption` flag set).
2. Configure overlay device-mapper devices.
3. Store resilience data in reserved resilience area.
4. Write new block to final media location.
5. Update JSON metadata (clear `in-reencryption` flag for moved unit).
6. Move segment offset.
7. Repeat until final block.
8. Remove reencryption metadata and wipe resilience/datashift remnants.

## 4) Reencryption protection logic

- Reencrypt keyslot is linked to an additional digest object.
- Digest input includes encryption keys and critical reencryption metadata.
- Digest must be validated on activation and before metadata manipulations (e.g., post-crash restart).
- Input encoding notes: version prefixes (`v2`/`v3`), big-endian integer serialization, string handling without trailing NUL.

## Dependencies Observed in Chunk

The chunk includes a references section and URI annotations that indicate normative or implementation dependencies:

- `cryptsetup` project/spec wiki
- `dm-crypt`
- `dm-integrity`
- JSON standard (ECMA-404)
- RFC 4648 (Base encodings)
- Argon2 paper/resource
- RFC 2898 (PBKDF)
- NIST AES (FIPS-197)
- NIST XTS guidance (SP 800-38E)
- Serpent / Twofish / AEGIS references
- OPAL 2.02 spec (TCG)
- Online LUKS2 reencryption document
- TKS1 anti-forensic scheme

Implementation/platform dependency statements in chunk:

- Reference implementation is in `libcryptsetup` on Linux.
- Runtime interaction with `udev`, `blkid`, and Linux device-mapper stack is assumed.

## Risks and Security/Operational Concerns (from visible text)

## 1) Tamper resistance limitations

- Redundancy + checksum mitigate random corruption but do not protect against intentional adversarial metadata modification.
- With physical access, attacker can alter metadata/ciphertext offsets/parameters or replace header.

## 2) Visibility risk for metadata

- Metadata is visible and trivially extractable unless separately protected.
- Extensions should encrypt sensitive token/metadata content.

## 3) Availability risk in keyslot area

- Keyslot binary area is not redundant; corruption there can cause irrecoverable key-material loss.

## 4) Reencryption hazard window

- Online reencryption is explicitly described as complex and as creating additional attack surface during temporary partial states.
- Guidance implies reencryption should not be left unfinished.

## 5) Hardware binding tradeoff (OPAL)

- OPAL usage changes trust model toward hardware trust.
- Metadata bound to specific hardware device when OPAL segment types are used.

## Unresolved / Cross-Chunk References

These items are visible but not fully resolvable from this chunk alone:

- Some stream text is fragmented and likely continues/clarifies in chunk `00002-of-00002`.
- PDF structural trailer/xref (`xref`, `trailer`, `startxref`) is not present in this chunk slice.
- Several chapter/section bodies referenced in extracted citations/anchors (e.g., detailed Section 3 schemas and some Section 4 subparts) may have complete context split across remaining bytes.
- Document history notes mention version `1.1.4` additions (inline `hw` tags extension, optional integrity key size for crypt segment), but full normative field definitions for those additions should be confirmed against remaining chunk bytes.
- Internal anchors (`cite.*`, subsection/figure labels) are visible, but full destination mappings may depend on objects outside this byte range.

## Notes on Extraction Quality

- The PDF text extraction from compressed streams yields token fragmentation (ligatures/hyphenation/split glyph runs), but core semantics and many exact identifiers/constants are still recoverable.
- Embedded font program streams are present in this chunk and were ignored for semantic analysis.
