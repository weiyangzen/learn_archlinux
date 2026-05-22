# Chunk Research: `sources/base-system/glibc/localedata/charmaps/BIG5-HKSCS` (chunk `chunk-c791d16f32ea-00001-of-00003`)

## Scope
- Source file: `sources/base-system/glibc/localedata/charmaps/BIG5-HKSCS`
- Byte range analyzed: `0-262144`
- This report only covers content visible in this chunk and does not infer unseen mappings beyond this byte range.

## High-level role of this file segment
- This is the beginning of a GNU libc charmap definition for the `BIG5-HKSCS` codeset.
- The chunk contains:
  - Chormap metadata/header declarations.
  - Start of `CHARMAP` table.
  - ASCII/control mappings (single-byte).
  - Large volume of two-byte BIG5-HKSCS mappings to Unicode code points.
- The chunk ends mid-table on a truncated line, so parsing/semantic closure is not present in this segment.

## Visible APIs / format surface
This file is data-driven but exposes a strict schema consumed by glibc localedata tooling.

### Header directives visible
- `<code_set_name> BIG5-HKSCS`
- `<mb_cur_max>  2`
- `<mb_cur_min>  1`
- `<comment_char> %`
- `<escape_char> /`
- Alias comment: `% alias BIG5HKSCS`
- Provenance comment mentions HKSCS-2008 update source.

### Table section marker
- `CHARMAP` appears and begins mapping declarations.
- `END CHARMAP` is not visible in this chunk.

### Mapping entry shapes observed
- Single-byte mapping form:
  - Example: `<U0000>     /x00         NULL`
- Two-byte mapping form:
  - Example: `<U43F0>     /x87/x40     <CJK>`
- Extended Unicode notation is present for non-BMP characters:
  - Example shape: `<U0002A3A9> /x89/x40     <CJK>`
- Inline commented-out composition candidates are present (disabled mappings):
  - `%<U00CA><U0304>     /x88/x62`
  - `%<U00CA><U030C>     /x88/x64`
  - `%<U00EA><U0304>     /x88/xa3`
  - `%<U00EA><U030C>     /x88/xa5`

## Data content observed in this chunk
- Early section maps C0 controls and ASCII range (`/x00`..`/x7f`) to named Unicode/control entries.
- A large contiguous CJK-heavy mapping body follows, mostly annotated `<CJK>`.
- Mixed-script and symbol additions are present in this chunk, including:
  - Latin letters with diacritics used in transliteration contexts.
  - IPA-like entries (for example `U0251`, `U0261`).
  - Technical symbols (`U23DA`, `U23DB`).
- The visible two-byte lead-byte region begins at `/x87` and advances through at least `/xbb` before chunk truncation.
- The final visible lines show mappings around `/xbb/xe2` onward, then a truncated terminal line:
  - Last complete lines include entries such as:
    - `<U9818>     /xbb/xe2     <CJK>`
    - `<U98AF>     /xbb/xe3     <CJK>`
    - `<U98B1>     /xbb/xe4     <CJK>`
    - `<U9903>     /xbb/xe5     <CJK>`
    - `<U9905>     /xbb/xe6     <CJK>`
    - `<U990C>     /xbb/xe7     <CJK>`
    - `<U9909>     /xbb/xe8     <CJK>`
  - Truncated tail token: `<U99C1>` (line incomplete in this chunk)

## Control flow / parser behavior implications
Although this is a declarative mapping file, there is parser-relevant flow:
- Header directives define decoding/encoding constraints (`mb_cur_min/max`, comment and escape syntax).
- `CHARMAP` starts the actionable mapping section.
- Each subsequent mapping line contributes one codeset-byte-sequence to Unicode mapping.
- Commented lines (starting with `%`) are ignored by parsers and function as disabled alternatives/documentation.
- Because this chunk ends mid-line and before `END CHARMAP`, this slice alone is not parse-complete.

## Dependencies
- Primary consumer dependency: glibc localedata/charmap build and runtime conversion machinery (iconv/charmap compilation path).
- Structural dependency on glibc charmap grammar:
  - angle-bracketed UCS notation (`<U...>`),
  - escaped byte tokens with `/xNN`,
  - section sentinels like `CHARMAP`/`END CHARMAP`,
  - comment semantics controlled by `<comment_char>`.
- Semantic dependency on external standard provenance noted in comments (HKSCS-2008), but this chunk itself is self-contained data.

## Risks and quality concerns visible in this chunk
- Chunk-local truncation risk:
  - The final line is cut (`<U99C1>` without byte mapping), so any parser run on this chunk alone would fail or be incomplete.
- Data-maintenance risk:
  - Very large hand-maintained mapping tables are prone to subtle duplication/omission errors; review requires full-file validation, not chunk-only inspection.
- Compatibility risk:
  - Presence of both BMP and non-BMP code points plus legacy byte sequences means converter behavior depends on strict parser conformance and complete table continuity across later chunks.
- Ambiguity-management risk:
  - Commented-out composed forms indicate normalization/representation decisions were made; consumers expecting decomposed forms may observe differences.

## Unresolved cross-chunk references
Because this is chunk `00001-of-00003`, several items are unresolved and must be confirmed in later chunks:
- Completion of the truncated terminal entry starting with `<U99C1>`.
- Continuation of mapping ranges beyond visible `/xbb/...` entries.
- Presence and location of `END CHARMAP`.
- Any additional metadata/trailer sections after mapping table termination.
- Full-table consistency checks (duplicate byte sequences, duplicate Unicode assignments where not intended, reserved gaps).

## Concrete evidence notes
- The inspected 0-262144 byte slice prints as 8,136 newline-terminated lines before truncation point.
- The file total size in repository is larger (`593429` bytes), confirming this chunk is partial by design.
