# Chunk Research: `sources/base-system/glibc/localedata/charmaps/BIG5` (chunk-af3f9f9d69a7-00001-of-00002)

## Scope
- Source file: `sources/base-system/glibc/localedata/charmaps/BIG5`
- Byte range analyzed: `0-262144` (inclusive start, exclusive end)
- Chunk size: `262,144` bytes
- Constraint note: Findings below are strictly from this chunk only.

## High-Level Role
This chunk contains the beginning and large middle portion of the GNU libc charmap definition for BIG5/CP950. It defines:
- charmap metadata/header directives,
- comments documenting provenance and caveats,
- the `CHARMAP` section start,
- a large set of Unicode-to-BIG5 byte mappings.

It does **not** include `END CHARMAP` within this byte range, so parsing/semantics complete only when chunk 2 is included.

## Visible Config/Data Surface

### Header directives (lines 1-5 in chunk-local line numbering)
- `<code_set_name> BIG5`
- `<mb_cur_max>  2`
- `<mb_cur_min>  1`
- `<comment_char> %`
- `<escape_char> /`

Implications:
- Declares variable-width multibyte encoding: min 1 byte, max 2 bytes.
- Comment syntax is `%...`.
- Byte escapes in mappings use `/xNN` form.

### Documentation comments (lines 6-23)
The comments state:
- CP950/BIG5 identity and version text (`0.92`),
- source mapping provenance,
- a list of irreversible mappings using `%IRREVERSIBLE%` marker notation,
- alias note (`BIG5-CP950`).

Observed typo-like artifacts in comments (`comercial`, `Aprhic`, `Irrevsible`) are documentary only; not executable semantics.

### CHARMAP section start and mapping table
- `CHARMAP` appears at line 24.
- Mapping lines begin line 25 and continue through end-of-chunk.
- `END CHARMAP` is not present in this chunk.

## Data Characteristics in This Chunk

### Quantitative summary
- Total split lines in chunk: `10,432`
- Class breakdown:
  - metadata lines: `5`
  - comment lines: `29`
  - blank lines: `1`
  - `CHARMAP` marker lines: `1`
  - mapping-like lines: `10,396` (strict non-`%IRREVERSIBLE%` regex)
- Chunk ends without trailing newline (`ends_with_newline=False`).

### Mapping coverage visible in chunk
- Earliest mapping:
  - `<U0000>  /x00  NULL (NUL)`
- ASCII/control block includes contiguous `/x00` through `/x7f` and also `/x80`:
  - `<U0080>  /x80  PADDING CHARACTER (PAD)`
- Transition to 2-byte BIG5-specific region starts at:
  - line 157: `<U3000>  /xa1/x40  IDEOGRAPHIC SPACE`
- Last complete-ish mapping at chunk boundary:
  - line 10432 begins `<U760A>  /xe2/xdf ...` but is truncated mid-comment token (`<C`).

### Encoding byte distribution (within visible mappings)
Using strict mapping extraction from this chunk:
- one-byte RHS entries: `129`
- two-byte RHS entries: `10,267`
- two-byte first-byte range currently seen: `a1` through `e2`
- first-byte bucket count observed: `66`
- last first-byte bucket (`e2`) is partial in this chunk, consistent with boundary cut.

### Irreversible marker usage seen in this chunk
- Two mapping entries explicitly prefixed with `%IRREVERSIBLE%` are present in this slice:
  - `%IRREVERSIBLE%<U5341>  /xa2/xcc`
  - `%IRREVERSIBLE%<U5345>  /xa2/xce`
- Additional irreversible items listed in comments (e.g., `/xf9/xe9` etc.) are not all visible in this chunk; some likely occur later (chunk 2).

## Control Flow / Parsing Semantics
This file is declarative data, not procedural code. Effective parse flow for this chunk is:
1. Read header directives (`code_set_name`, byte-width limits, comment/escape chars).
2. Ignore `%` comment lines.
3. Enter mapping mode at `CHARMAP`.
4. Parse mapping rows of form `<Uhhhh> /xNN` or `<Uhhhh> /xNN/xNN`, optionally prefixed by `%IRREVERSIBLE%`.
5. Continue until `END CHARMAP` (not reached in this chunk).

Because the chunk terminates mid-line and before `END CHARMAP`, this slice alone is intentionally non-self-contained for a full parser.

## Dependencies

### Internal/logical dependencies
- Depends on glibc localedef/charmap parser conventions for:
  - directive keys (`<code_set_name>`, `<mb_cur_max>`, etc.),
  - `%` comments,
  - `/xNN` escape interpretation,
  - `%IRREVERSIBLE%` marker behavior.

### External provenance dependencies (documented in comments)
- Mapping sources are declared in comments (Unicode vendor mapping and Aprhic table), but these are informational here and not runtime dependencies.

## Risks and Quality Notes
- **Chunk-boundary truncation:** Last line is cut (`<U760A> ... <C`), so any per-chunk parser must avoid assuming line completeness.
- **No terminator in chunk:** `END CHARMAP` absent; validators must defer completeness checks to merged file/chunk 2.
- **Potential irreversible mapping handling:** Consumers that ignore `%IRREVERSIBLE%` may lose round-trip fidelity metadata.
- **Human comment typos:** Non-functional, but can mislead automated provenance extraction if tooling expects exact spellings.

## Unresolved Cross-Chunk References
Items that must be confirmed in `chunk-af3f9f9d69a7-00002-of-00002`:
- Presence/location of `END CHARMAP`.
- Continuation/completion of the truncated mapping line for `<U760A> /xe2/xdf ...`.
- Remaining mappings for first-byte groups after the partial `e2` group.
- Additional `%IRREVERSIBLE%` mapping entries listed in header comments (not all visible here, especially `/xf9/xe9`..`/xf9/xfd`).
- Any trailing aliases/metadata beyond mapping body (if present in the file tail).

## Evidence Snapshots (chunk-local line numbers)
- Header directives: lines `1-5`
- `CHARMAP` start: line `24`
- ASCII/extended single-byte boundary: lines `152-157`
- `%IRREVERSIBLE%` mapping entries: lines `420` and `422`
- Chunk tail truncation: line `10432` ends with `... /xe2/xdf <C`
