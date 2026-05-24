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
