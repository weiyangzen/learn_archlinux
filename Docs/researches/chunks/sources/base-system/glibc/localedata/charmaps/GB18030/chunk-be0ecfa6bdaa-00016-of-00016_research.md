### `sources/base-system/glibc/localedata/charmaps/GB18030` (chunk `chunk-be0ecfa6bdaa-00016-of-00016`)

- **Purpose**
  - Final segment of the GB18030 charmap: closes out a very large set of 4-byte mappings (mostly `<Private Use>` code points), then defines terminal/display `WIDTH` rules used by locale tooling.
  - Contains both `END CHARMAP` and `END WIDTH`, so this chunk is structurally critical for parser completeness.

- **Important symbols/configuration**
  - Massive contiguous mapping ranges like `<U00105780>..<U0010FFFD> /x.. /x.. /x.. /x30 <Private Use>`, advancing through byte prefixes (`/xdf/...` to `/xe3/...`).
  - `WIDTH` section comments explicitly state derivation basis: **Unicode 5.0.0** and generated lists from `EastAsianWidth.txt`, `PropList.txt`, and `UnicodeData.txt`.
  - Key rule note: range execution is by **multibyte encoding order**, not simple Unicode scalar order (example given in-file).
  - Two-byte width block includes a deliberate discontinuity:
    - `<U4E02>...<U0148> 2`
    - `<U01F9> 1`
    - `<U0261>...<UE4C5> 2`
  - Four-byte width block sets many code points to width `2`, and combining/format/zero-width classes to `0` (large explicit ranges).

- **Dependencies**
  - Depends on Unicode data snapshots and East Asian width classification logic reflected in comments.
  - Depends on glibc locale/charmap consumers accepting `CHARMAP`/`WIDTH` grammar and range semantics.

- **Integration role**
  - Acts as authoritative GB18030 mapping + width metadata for locale generation/runtime behavior (character conversion and display width decisions in libc locale contexts).
  - As final chunk, it finalizes parse boundaries and guarantees the file is consumable end-to-end.

- **Risks**
  - Unicode-version drift: width table is tied to Unicode 5.0-era data; modern rendering expectations may differ.
  - Private Use mappings are inherently non-interoperable across systems unless the same mapping contract is shared.
  - Editing risk is high: incorrect range endpoints/order can silently break conversion or width behavior due to multibyte-order semantics.
  - Missing/incorrect width-0 entries can cause cursor movement/alignment bugs in CJK terminal/UI contexts.

- **Study notes**
  - Treat this file as generated/curated data, not hand-edited logic.
  - When auditing changes, verify:
    - `END CHARMAP` and `END WIDTH` presence.
    - Continuity of private-use byte sequence progression.
    - Width-rule consistency against intended Unicode/EastAsianWidth baseline.
  - If upgrading Unicode basis, regenerate width lists systematically rather than patching individual ranges.
