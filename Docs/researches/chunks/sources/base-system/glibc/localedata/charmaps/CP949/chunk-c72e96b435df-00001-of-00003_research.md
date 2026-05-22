# Chunk Research: `sources/base-system/glibc/localedata/charmaps/CP949` (`chunk-c72e96b435df-00001-of-00003`)

## Scope
- Analyzed byte range: `0-262144` only.
- Source file size observed locally: `733536` bytes.
- Chunk size observed: `262144` bytes.
- Chunk SHA-256: `dc0a023d1a37f1a492b4850de85298fe58d6588f5bb501973ac972ef31e19247`.
- This report is intentionally limited to content visible in this chunk.

## High-level role
- This file is a GNU libc `charmap` definition for code set `CP949`.
- The visible content is declarative locale/charmap data: metadata directives plus a large `CHARMAP` mapping table.
- This chunk covers the beginning of the file, including ASCII mappings and an extended run of 2-byte Hangul mappings.

## Visible APIs / config surface
The "API" here is the glibc `localedef`/locale-data file format and its directives.

1. Header directives (lines 1-5)
- `<code_set_name> CP949`
- `<comment_char> %`
- `<escape_char> /`
- `<mb_cur_max> 2`
- `<mb_cur_min> 1`

2. Provenance/comments (lines 6-9)
- Version comments identify upstream mapping source and local glibc adjustment note.
- Comment claims added mappings for `/xa2/xe6` and `/xa2/xe7`.

3. Section marker
- `CHARMAP` begins at line 11.
- `END CHARMAP` is not present in this chunk.

4. Mapping entry grammar (repeated)
- Pattern: `<UXXXX>` or `<UXXXXX>` Unicode symbolic name, byte sequence (`/xNN` or `/xNN/xNN`), and human-readable comment.
- Example forms visible:
  - `<U0041> /x41 LATIN CAPITAL LETTER A`
  - `<UAC02> /x81/x41 HANGUL SYLLABLE GAGG`

## Data inventory (chunk-local)

### Structural counts
- Decoded lines in chunk: `5605`.
- Mapping-like lines (`<...>` with `/x` bytes): `5594`.
- Unique mapping symbolic names in chunk: no duplicates detected.

### Single-byte region in this chunk
- `128` single-byte mappings.
- Visible single-byte range is exactly `0x00` through `0x7F` (ASCII/control set).
- No single-byte mappings above `0x7F` appear in this chunk.
- Last visible single-byte line: `<U007F> /x7f DELETE (DEL)` (line 139).

### Double-byte region in this chunk
- `5466` double-byte mappings.
- First visible double-byte mapping: `<UAC02> /x81/x41 ...` (line 140).
- Double-byte lead bytes visible: `0x81` to `0x9F` (`31` unique lead values).
- Double-byte trail bytes visible follow CP949-style set:
  - `0x41-0x5A`, `0x61-0x7A`, `0x81-0xFE` (`178` unique trails).

### Chunk boundary condition
- Chunk ends mid-line at line 5605: `<UC762>     /x9f/xca     HANGUL S`
- Boundary slice from the underlying file shows the full text continues in next chunk (`... HANGUL SYLLABLE YILM` then next mapping `<UC763> ...`).

## Control flow / processing semantics
- No executable control flow exists in the file itself (no functions, branches, loops).
- Effective processing order for consumers (`localedef`/glibc tooling) is still important:
1. Parse header directives (`code_set_name`, escape/comment chars, multibyte min/max).
2. Enter `CHARMAP` block.
3. Consume mapping rows sequentially until `END CHARMAP` (not yet visible in this chunk).

## Dependencies

### Format/tooling dependencies
- Depends on GNU libc locale tooling that understands charmap syntax (`localedef`-style parser).
- Depends on symbolic Unicode notation (`<UXXXX>`) being interpreted per charmap conventions.

### Data/provenance dependency (commented)
- Header comment references upstream vendor mapping file (`CP949.TXT` from unicode.org FTP path) and glibc-local mapping adjustment note.
- Within this chunk, the referenced added byte pairs `/xa2/xe6` and `/xa2/xe7` are mentioned only in comments; corresponding mapping rows are not visible here.

## Risks and fragility (from visible chunk)
- Truncation risk for analysis: chunk ends in the middle of an entry, so correctness/completeness of the mapping table cannot be validated from this chunk alone.
- Declarative-data fragility: a one-byte typo in mapping lines can silently alter encoding behavior.
- Comment-vs-data drift risk: comments claim extra mappings, but their concrete rows are outside this chunk; verification deferred.
- Parser strictness risk: malformed or partial lines (as seen at chunk edge) would break parser behavior if present in full file; here it is only a chunk artifact.

## Unresolved cross-chunk references
Must inspect later chunks (`00002-of-00003`, `00003-of-00003`) to resolve:
1. Completion of the truncated `<UC762> /x9f/xca ...` line.
2. Remaining `CHARMAP` mappings beyond lead byte `0x9F`.
3. Presence/location of the `/xa2/xe6` and `/xa2/xe7` mapping rows referenced in comments.
4. `END CHARMAP` marker and any trailing sections/directives.
5. Any duplicate/conflicting byte-to-Unicode mappings outside this chunk.

## Evidence notes
- First lines confirm config directives and `CHARMAP` start.
- Last bytes in this chunk end with ASCII text fragment `HANGUL S`, confirming mid-line cutoff at byte `262144`.
- The file as a whole is substantially larger (`733536` bytes), consistent with multi-chunk continuation.
