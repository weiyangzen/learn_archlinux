# Research: sources/security/openssl/doc/build.info

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/doc/build.info`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/doc/build.info/chunk-b1f2b4efa222-00001-of-00002_research.md` |
| 2 | 262144-307468 | `Docs/researches/chunks/sources/security/openssl/doc/build.info/chunk-b1f2b4efa222-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b1f2b4efa222-00001-of-00002`

## `sources/security/openssl/doc/build.info` (CHUNK `00001/00002`)

### Purpose
Defines OpenSSL documentation build rules, mapping POD sources to generated HTML and manpages. This chunk is primarily a large declarative manifest for doc targets.

### Important symbols / configuration
- `SUBDIRS = man1`: declares at least one doc subdir at top.
- `DEPEND[target]=source`: dependency edges for generated docs.
- `GENERATE[target]=source`: generation rules for each output file.
- `DEPEND[...,]{pod}=...pod.in` + `GENERATE[...]=...pod.in`: template-driven POD generation (notably many `man1/openssl-*.pod`).
- `IMAGEDOCS[manX]=`: image-doc slots exist but are empty here.
- `HTMLDOCS[man1|man3|man5|man7]=...`: explicit HTML output inventories.
- `MANDOCS[man1|man3|man5|man7]=...`: explicit roff manpage inventories.

### Dependencies
- Primary inputs: `man1/*.pod`, `man3/*.pod`, `man5/*.pod`, `man7/*.pod`, plus several `*.pod.in`.
- Outputs:
  - `html/man{1,3,5,7}/*.html`
  - `man/man{1,3,5,7}/*.{1,3,5,7}`
- Tooling is implicit: this format is consumed by OpenSSL’s build/doc generation system (not raw Makefile syntax).

### Integration role
Acts as the doc build contract for a large portion of CLI and API reference docs:
- `man1`: command docs (`openssl-*`, `CA.pl`, `tsget`, etc.).
- `man3`: C API docs (very large list across ASN1/BIO/EVP/SSL/X509/etc.).
- `man5`: config formats.
- `man7`: algorithm/provider overviews.

### Risks
- High maintenance burden: manually enumerated target lists can drift from actual files.
- Consistency risk: missing or stale `DEPEND`/`GENERATE` pair can silently drop docs.
- Template risk: `.pod.in` updates require correct regeneration wiring.
- Chunk is incomplete (ends mid-entry at `EVP_KDF-TLS1_PRF...`), so full file validation is not possible from this view alone.

### Study notes
- Treat this as a generated-or-curated manifest, not logic-heavy code.
- For impact analysis, search for one symbol across all four places:
  - `DEPEND[...]`
  - `GENERATE[...]`
  - `HTMLDOCS[...]`
  - `MANDOCS[...]`
- Most likely breakages from edits: target naming mismatches, section misclassification (`man1` vs `man3`), or missing inclusion in `HTMLDOCS`/`MANDOCS`.

### Chunk 2: `chunk-b1f2b4efa222-00002-of-00002`

## `sources/security/openssl/doc/build.info` (CHUNK `...00002-of-00002`)

### Purpose
This chunk is the doc-build manifest section that maps `man7/*.pod` sources to generated outputs:
- HTML pages under `html/man7/*.html`
- Unix manpages under `man/man7/*.7`

It also declares the aggregate doc sets (`HTMLDOCS[man7]`, `MANDOCS[man7]`) and images used by man7 docs (`IMAGEDOCS[man7]`).

### Important symbols / configuration
- `DEPEND[target]=source`: declares source dependency for each generated doc artifact.
- `GENERATE[target]=source`: defines generation rule for that artifact.
- Repeated pattern for each man7 topic (EVP ciphers/KDF/MAC/MD/PKEY/RAND/signature, providers, guides, QUIC, TLS, etc.).
- `DEPEND[man7/openssl_user_macros.pod]{pod}=man7/openssl_user_macros.pod.in` + `GENERATE[...]`:
  - indicates a templated/intermediate POD source (`.pod.in` -> `.pod`) before rendering.
- `IMAGEDOCS[man7]` lists diagram assets (`cipher.png`, `digest.png`, `kdf.png`, `mac.png`, `pkey.png`, `rand.png`).
- `HTMLDOCS[man7]` and `MANDOCS[man7]` enumerate publishable outputs explicitly.

### Dependencies
Direct dependencies shown in this chunk:
- Large set of `man7/*.pod` files.
- One `man7/*.pod.in` template source (`openssl_user_macros.pod.in`).
- Man7 image assets in `man7/img/*`.
- Build system logic that interprets `DEPEND/GENERATE/HTMLDOCS/MANDOCS/IMAGEDOCS` keys (defined outside this chunk).

### Integration role
This section is the central registry linking documentation sources to installable/generated artifacts for section-7 docs. It ensures doc generation and packaging include:
- algorithm/provider reference docs,
- OpenSSL guides (migration, TLS/QUIC),
- API lifecycle and architecture docs,
- both HTML and manpage output forms.

### Risks
- High manual-maintenance surface: very long mirrored lists can drift.
- Inconsistency risk between per-file `DEPEND/GENERATE` entries and aggregate `HTMLDOCS` / `MANDOCS` lists.
- Missing/renamed `man7/*.pod` files would break generation targets.
- Template pipeline risk for `openssl_user_macros.pod.in` if preprocessing step changes.

### Study notes
- This chunk appears to be mostly declarative and repetitive; likely machine-assisted maintenance would reduce drift risk.
- Presence of PQC-related pages (`ML-KEM`, `ML-DSA`, `SLH-DSA`) suggests this manifest tracks modern OpenSSL provider-era docs.
- For deeper understanding, compare with chunk 1 for surrounding build variables/macros and how these lists are consumed.
