## `sources/base-system/glibc/localedata/charmaps/UTF-8` (chunk `00001/00012`, bytes `0-262144`)

**Purpose**
- Defines the UTF-8 charmap mapping from Unicode code points (`<U....>`) to byte sequences (`/x..`) in glibc localedata format.
- Serves as foundational encoding data for locale/character conversion tooling in the glibc localedata pipeline.

**Important symbols/configuration seen**
- Header directives:
  - `<code_set_name> UTF-8`
  - `<comment_char> %`
  - `<escape_char> /`
  - `<mb_cur_min> 1`
  - `<mb_cur_max> 6`
- Metadata comments:
  - Generated (`% CHARMAP generated using utf8_gen.py`)
  - Alias (`% alias ISO-10646/UTF-8`)
- `CHARMAP` section entries use pattern:
  - `<UXXXX>  /x..[/x..../x..]  NAME`
- Coverage in this chunk starts at U+0000 and extends deep into multiple scripts (Latin, Greek, Cyrillic, Armenian, Hebrew, Arabic, Indic scripts, Thai/Lao/Tibetan, Myanmar, Georgian, Hangul Jamo, Ethiopic, Cherokee, Canadian Syllabics), ending mid-line at chunk boundary.

**Dependencies / integration role**
- Depends on the charmap parser conventions (comment/escape chars, `<U...>` tokens, hex byte syntax).
- Generated-source dependency on `utf8_gen.py` (manual edits are likely non-authoritative).
- Integrates as a canonical UTF-8 mapping source for locale definition/build artifacts.

**Risks / attention points**
- `mb_cur_max` is `6`; modern UTF-8 practice is typically max 4 bytes, so downstream assumptions must match this file’s declared policy.
- This is only chunk 1/12 and ends mid-entry (`<U1635>`), so completeness/correctness of full table cannot be judged yet.
- Any mapping error would have high blast radius (conversion/locale behavior across many scripts).

**Study notes**
- In later chunks, verify:
  - Continuation and final terminators/section endings.
  - Whether non-scalar/surrogate handling is explicitly represented or excluded.
  - Consistency of generated mapping style and absence of accidental manual drift.
