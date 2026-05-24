# Research: sources/base-system/cryptsetup/docs/on-disk-format-luks2.pdf

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/cryptsetup/docs/on-disk-format-luks2.pdf`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/cryptsetup/docs/on-disk-format-luks2.pdf/chunk-87752dd39c6c-00001-of-00002_research.md` |
| 2 | 262144-373682 | `Docs/researches/chunks/sources/base-system/cryptsetup/docs/on-disk-format-luks2.pdf/chunk-87752dd39c6c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-87752dd39c6c-00001-of-00002`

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

### Chunk 2: `chunk-87752dd39c6c-00002-of-00002`

# Chunk Research: `on-disk-format-luks2.pdf` (chunk-87752dd39c6c-00002-of-00002)

## Scope
- Source file: `sources/base-system/cryptsetup/docs/on-disk-format-luks2.pdf`
- Byte range analyzed: `262144-373682`
- This chunk is the **tail region** of the PDF and includes final embedded font data, object streams, PDF catalog/name-tree structures, xref stream, trailer-equivalent metadata, and EOF marker.

## High-level findings
- This byte range does **not** contain much plain LUKS2 prose content; it mainly contains PDF internals.
- It includes:
  - Embedded Type1 font programs and CMap resources.
  - Two `/ObjStm` compressed object streams (`608 0 obj`, `676 0 obj`) that hold many logical PDF objects.
  - Final document metadata (`705 0 obj`).
  - Cross-reference stream (`706 0 obj`) and `startxref`/`%%EOF` terminator.
- Important navigational data for the document is present via `/Names` tree entries (sections, subsections, citations, listings, pages, table/figure captions).

## Visible APIs/config/data in this chunk

### 1) PDF structural objects and trailer-equivalent data
- `706 0 obj`:
  - `/Type /XRef`
  - `/Index [0 707]`
  - `/Size 707`
  - `/W [1 3 1]`
  - `/Root 704 0 R`
  - `/Info 705 0 R`
  - `/ID [<59AEAE57900DA8FBEFECFE69326131C0> <59AEAE57900DA8FBEFECFE69326131C0>]`
  - `/Filter /FlateDecode`
- File terminator in chunk:
  - `startxref` value: `371718`
  - `%%EOF`

### 2) Catalog and top-level navigation graph
From `676 0 obj` (`/Type /ObjStm`), decoded logical objects include:
- `704`:
  - `<< /Type /Catalog /Pages 651 0 R /Outlines 652 0 R /Names 703 0 R /PageMode/UseOutlines /OpenAction 157 0 R >>`
- `703`:
  - `<< /Dests 702 0 R >>`
- `702`, `700`, `701`, `693..699`:
  - Name-tree hierarchy via `/Kids` and `/Limits`.
- `651`:
  - Root pages node with `/Count 23` and `/Kids [186 0 R 333 0 R 421 0 R 497 0 R]`.
- `652`:
  - Outline root `<< /Type /Outlines /First 7 0 R /Last 95 0 R /Count 4 >>`.

### 3) Name-tree data (destinations/bookmarks/indexed anchors)
Decoded objects in `676` and `608` include extensive `/Names` entries such as:
- Sections/subsections/subsubsections:
  - `section.1`, `section.2`, `section.3`, `section.4`
  - `subsection.4.10`, `subsubsection.4.10.1`, etc.
- Page anchors:
  - `page.1` ... `page.23`
- Listing anchors:
  - `lstlisting.-1`, `lstlisting.-2`
  - `lstnumber.-1.*`, `lstnumber.-2.*`
- Caption anchors:
  - `figure.caption.*`, `table.caption.*`
- Citation anchors:
  - `cite.Argon2`, `cite.TKS1`, `cite.aes`, `cite.cryptsetup`, `cite.luks1`, `cite.luks2reenc`, `cite.twofish`, etc.

These are useful as a semantic index of document topics even though primary prose is not visible in this slice.

### 4) Embedded font and text-mapping resources
- Font program streams (Type1/PostScript-like programs):
  - `615`, `617`, `619`, `621`, `623`, `625`, `627`
  - Visible font metadata includes AMS Computer Modern families and CM-Super derivative (`SFRM1000`).
- ToUnicode/CMap streams:
  - `629..650`
  - Examples: `TeX-cmbx10-builtin-0`, `TeX-cmr10-builtin-0`, `TeX-cmtt10-builtin-0`, `TeX-tcrm1000-cm-super-ts1-0`.
- Font descriptors and font dictionary objects are carried inside `608` object stream (e.g., `607,610,...,628`, and logical font objects `173,174,176,...`).

### 5) PDF producer metadata
- `705 0 obj` contains:
  - `/Producer (pdfTeX-1.40.26)`
  - `/Creator (LaTeX with hyperref)`
  - `/CreationDate (D:20250616133512+02'00')`
  - `/ModDate (D:20250616133512+02'00')`
  - `/PTEX.Fullbanner ... TeX Live 2025/dev/Debian ...`

## Control flow and processing semantics (inferred from this chunk)
1. A PDF reader seeks to `startxref` (`371718`) and loads `706` (`/Type /XRef`).
2. From `706`, it resolves `/Root 704 0 R` and `/Info 705 0 R`.
3. Catalog object `704` routes navigation:
   - Page tree via `/Pages 651 0 R`.
   - Outline tree via `/Outlines 652 0 R`.
   - Name destinations via `/Names 703 0 R`, then `/Dests 702 0 R` and child nodes (`700/701`, then `693..699`, then leaves `653..692,675,677..689`, etc.).
4. Text rendering depends on font objects and ToUnicode maps packed in object streams and standalone streams.
5. `/OpenAction 157 0 R` defines initial open behavior, but target object `157` is outside this chunk.

## Dependencies observed in this chunk
- PDF feature dependencies:
  - Flate decoding (`/Filter /FlateDecode`) for most streams.
  - Object streams (`/Type /ObjStm`), cross-reference stream (`/Type /XRef`), Name trees, Outlines.
- Toolchain provenance:
  - Built with `pdfTeX` + `LaTeX hyperref`.
- Font/content dependencies:
  - Embedded Computer Modern/AMS/CM-Super fonts and generated TeX CMaps.

## Risks and caveats
- Chunk-level limitation: most user-facing text content is not directly visible here; this region is largely structural/font data.
- Interpretation risk: semantic conclusions about document sections come from anchor names, not full prose.
- Cross-reference reliance: many object references in this tail point to objects outside the chunk; validating end-to-end meaning requires earlier byte ranges.
- Binary parsing sensitivity: stream decoding assumes correct boundaries and Flate payload integrity; malformed extraction would distort inferred object content.

## Unresolved cross-chunk references
The following references are visible but target objects are outside this chunk and cannot be fully resolved here:

- Catalog open action:
  - `704 -> /OpenAction 157 0 R`
- Page tree leaf nodes and pages:
  - `651 -> Kids [186,333,421,497]` are present, but their child page objects reference many page objects outside this chunk (e.g., `158,198,214,224,233,271,...,557`).
- Outline actions/titles:
  - Outline nodes (`7,11,15,...,155`) reference `/A` and `/Title` objects (`4,8,9,12,...,156`) mostly outside the chunk.
- Names tree destinations:
  - Name entries reference numerous target objects outside this chunk (e.g., section anchors like `6,22,38,94,...`; page anchors like `171,200,...`; citation anchors like `396,519,220,...`).
- Font descriptor back-references:
  - Descriptors in object stream `608` reference `/FontFile` objects such as `606 0 R`, `611 0 R`, etc., where some font file objects may lie outside the chunk.

## Notes specific to LUKS2 research value
- Direct LUKS2 format details are minimal in this slice.
- However, this chunk confirms document organization breadth via named anchors:
  - Multiple sections/subsections/subsubsections.
  - Multiple code/listing anchor ranges (`lstnumber.-1.*`, `lstnumber.-2.*`).
  - Cryptographic/topic citations (`Argon2`, `aes`, `luks1`, `luks2reenc`, etc.), useful for targeted lookup in other chunks.
