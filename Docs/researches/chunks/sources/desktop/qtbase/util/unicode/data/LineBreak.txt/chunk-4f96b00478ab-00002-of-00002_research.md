### CHUNK Notes: `LineBreak.txt` (supplementary-plane tail)
File: [sources/desktop/qtbase/util/unicode/data/LineBreak.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/util/unicode/data/LineBreak.txt)

**Purpose**
- This chunk defines Unicode line-break classes for high code points near the end of the table, especially CJK Extension ranges, tag/variation selector code points, and private-use planes.

**Important symbols / configuration**
- Format is `codepoint-or-range ; LB_CLASS # metadata`.
- `ID` (Ideographic): assigned to large CJK ranges, including many currently reserved `Cn` slots in those blocks.
- `CM` (Combining Mark): used for `E0001` (LANGUAGE TAG), `E0020..E007F` (tag chars), `E0100..E01EF` (variation selectors).
- `XX` (Unknown): used for private-use planes `F0000..FFFFD` and `100000..10FFFD`.

**Dependencies**
- Data-driven dependency on Unicode Line Break property definitions (UAX #14 style data format/classes).
- Consumed by Qt Unicode tooling/code generation under `qtbase/util/unicode` to produce runtime line-breaking behavior.

**Integration role**
- Acts as a terminal segment of the line-break property map for supplementary planes.
- Ensures East Asian ideographs in very high ranges are treated as ideographic for wrapping, while private-use stays unknown-class.

**Risks**
- Unicode-version drift: future Unicode releases may reassign currently reserved ranges; stale data can cause incorrect wrapping.
- Misclassification impact is broad because ranges are large (thousands of code points), so one class error affects many characters.
- `XX` handling depends on algorithm fallback in downstream implementation; behavior can differ if fallback rules change.

**Study notes**
- Notable policy choice: reserved CJK slots are proactively marked `ID`, likely for forward-compatible East Asian wrapping behavior.
- Tag/variation-selector ranges being `CM` means they should attach to a base character in line-breaking decisions rather than forming standalone break opportunities.
