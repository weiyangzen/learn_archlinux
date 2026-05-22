# Chunk Research: `sources/base-system/glibc/localedata/charmaps/EUC-KR` (chunk-c7bd3801009e-00001-of-00002)

## Scope
- Source file: `sources/base-system/glibc/localedata/charmaps/EUC-KR`
- Byte range analyzed: `0-262144`
- This report is strictly limited to content visible in this chunk.

## High-Level Purpose (from visible content)
- This chunk is the beginning of a glibc charmap definition for `EUC-KR`.
- It defines metadata (`<code_set_name>`, comment/escape chars, and multibyte bounds) and then a `CHARMAP` table mapping Unicode code points (`<U....>`) to encoded EUC-KR byte sequences (written with `/xNN` syntax).

## Visible Configuration / Data Schema
- Header directives at file start:
  - `<code_set_name> EUC-KR`
  - `<comment_char> %`
  - `<escape_char> /`
  - `<mb_cur_max> 2`
  - `<mb_cur_min> 1`
- Section start marker:
  - `CHARMAP`
- Comment-delimited subsections visible:
  - `% ASCII`
  - `% C1 area.`
  - `% KS C 5601-1992`
- Mapping record format (as seen):
  - `<UXXXX>     /xNN         DESCRIPTION`
  - `<UXXXX>     /xNN/xNN     DESCRIPTION`
- Descriptions include control character names for ASCII/C1 and `<CJK>` for KS C 5601 mappings.

## Visible APIs / Interfaces
- There are no callable functions/APIs in this artifact.
- The effective interface is data-driven: glibc localedef/charmap consumers parse this declarative file format.
- Contract exposed by this chunk:
  - Encoding name: `EUC-KR`
  - Valid character byte-width in this encoding: 1 or 2 bytes
  - Deterministic code point -> byte mapping lines

## Control Flow (Data Parsing Perspective)
- No imperative control flow exists in the file itself.
- Implied parser flow for this chunk:
  1. Read header directives.
  2. Enter `CHARMAP` section.
  3. Parse mapping rows sequentially.
  4. Continue until `END CHARMAP` (not present in this chunk).
- Therefore, this chunk is a prefix of a larger table and cannot independently close parsing.

## Observed Mapping Content in This Chunk
- Total complete mapping lines visible in chunk: `6698`
- One-byte mappings: `160`
  - Covers ASCII and C1 controls/characters in visible data.
- Two-byte mappings: `6538`
  - Labeled as `% KS C 5601-1992` and `<CJK>`.
- Two-byte trail-byte pattern observed:
  - Second byte spans `/xa1` through `/xfe` (94 values), consistent with 94-cell rows.
- Lead-byte distribution within visible chunk:
  - Includes single-byte leads (`00`..`9f`) for 1-byte entries.
  - For multibyte rows, lead bytes are visible from `a1` through `eb` with dense 94-entry rows.
  - `ec` is started but only partially present in this chunk.

## Dependencies (Visible/Implied)
- Format dependency:
  - glibc charmap syntax and parser expectations (header tokens, `CHARMAP` block, `/xNN` escapes).
- Data dependency:
  - KS C 5601-1992 code table content is embedded as static mappings.
- Cross-file/runtime dependency (implied, not shown here):
  - Locale build tooling (`localedef`) that consumes this charmap.

## Risks / Quality Concerns in This Chunk
- Chunk truncation risk:
  - The byte range ends mid-token with trailing fragment: `'<U4'`.
  - Parsing this chunk alone would fail because a mapping line is incomplete and `END CHARMAP` is absent.
- Validation risk if processed out of context:
  - Any tooling that treats this chunk as a full file may report syntax errors due to the hard cut.
- Semantics risk (limited):
  - Mapping correctness cannot be fully assessed until remaining chunk(s) confirm completion and potential duplicate/conflict checks across full file.

## Unresolved Cross-Chunk References
- The mapping entry that begins with `'<U4'` at the end of this chunk is incomplete and must be resolved by the next chunk.
- `CHARMAP` termination (`END CHARMAP`) is not present here and must appear later.
- Any post-`CHARMAP` sections (if present in full file) are not visible in this range.
- Final lead-byte coverage for the `% KS C 5601-1992` region is incomplete in this chunk (lead `ec` only begins here).

## Concrete Boundary Evidence
- Last complete line in this chunk:
  - `<U4E8C>     /xec/xa3     <CJK>`
- Trailing partial fragment after final newline:
  - `<U4`
- Presence checks in this chunk:
  - `CHARMAP`: present
  - `END CHARMAP`: not present

## Notes for Merger Stage
- This is a chunk-level report only; no per-file merged report is produced here.
- Merger should reconcile:
  - Completion of truncated final mapping line
  - Presence/location of `END CHARMAP`
  - Any additional sections beyond this chunk
  - Full-file consistency checks (duplicates, ordering, completeness)
