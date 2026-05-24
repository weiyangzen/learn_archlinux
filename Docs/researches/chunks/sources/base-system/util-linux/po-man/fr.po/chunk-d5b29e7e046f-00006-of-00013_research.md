## CHUNK Notes — `sources/base-system/util-linux/po-man/fr.po` (bytes `1310720-1572864`)

### Purpose
This chunk is part of the French man-page translation catalog for util-linux (`po-man`).  
It maps English man-page source strings (`msgid`) to French translations (`msgstr`) for multiple tools, notably `ldattach`, `losetup`, `lscpu`, `lsipc`, `lsirq`, `lsmem`, `lsns`, and a large section of `mount(8)`.

### Important symbols/configuration
- PO mechanics present throughout:
  - `msgid` / `msgstr` pairs.
  - Flags such as `#, fuzzy` (translation needs review).
  - `#| msgid` previous-source history markers.
  - `#, no-wrap` formatting constraints.
  - Source anchors like `#: ../sys-utils/<tool>.adoc:<line>`.
- Man-page syntax embedded in strings must stay exact:
  - Option forms (`*--remove*`, `*--loop-ref*`, `*--arm-id*`, `*--hierarchic*`, `*--beneath*`, etc.).
  - Inline markup, escapes (`\\r`, `\\x<code>`, `\\040`), and code-like examples.
- This chunk includes several newly added upstream paragraphs/options where French translation is missing (`msgstr ""`) or marked fuzzy.

### Dependencies and integration role
- Depends on upstream AsciiDoc man sources under `../sys-utils/*.adoc` (via `#:` references).
- Consumed by localization tooling for man-page output; correctness directly affects French CLI documentation quality.
- Integration impact is broad: this one PO file centralizes user-facing docs across many core system utilities.

### Risks
- **Documentation drift:** many `fuzzy` entries indicate upstream text changed but translations were not fully reconciled.
- **Untranslated content:** empty `msgstr` entries will surface English text in French docs, creating mixed-language output.
- **Semantic risk in options:** subtle option semantics (especially in `mount(8)` and `losetup(8)`) are easy to mistranslate; wrong wording can cause operational mistakes.
- **Formatting breakage risk:** any mismatch in markup/escapes/placeholders can break rendering or alter meaning.
- Minor anomaly: chunk begins with `zzy`, which looks like an artifact/noise marker worth validating.

### Study notes
- Prioritize review of fuzzy/empty entries in:
  - `ldattach` (`--mtu`/CMUX behavior),
  - `losetup` (lifecycle, `--remove`, `--loop-ref`, `--direct-io`),
  - `lscpu` (new table/list/ARM options),
  - `mount(8)` (new kernel mount API semantics, `ro=vfs/fs`, `X-mount.*` options).
- Verify strict option-token fidelity and escaped sequences before accepting updates.

