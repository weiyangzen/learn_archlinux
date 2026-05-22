# Chunk Research Report

## Scope
- Worker slot: `60`
- Source: `sources/base-system/bash/po/fr.po`
- Chunk id: `chunk-53f5e3e49b66-00001-of-00002`
- Byte range analyzed: `0-262144`
- File size observed: `264601` bytes
- Chunk size observed: `262144` bytes
- Coverage note: this chunk covers most of the file and ends before EOF; remaining bytes are handled by chunk `00002`.

## What This Chunk Contains
- GNU gettext PO catalog content for Bash French translations (`Language: fr`).
- Standard PO header metadata block (`msgid ""` / `msgstr ""`) with translation/project configuration.
- Large set of active translation entries with source references (`#:`), flags (notably `#, c-format`), and translated strings.
- A trailing section of obsolete entries (`#~ msgid` / `#~ msgstr`) near the end of this chunk.
- Chunk ends in the middle of an obsolete entry string, indicating an intentional cross-chunk split.

## Visible APIs / Config / Data Contracts

### 1) PO Header Configuration
Visible header fields define catalog-level behavior and are part of the gettext data contract:
- `Project-Id-Version: bash-5.3-rc2`
- `POT-Creation-Date: 2025-04-22 09:37-0400`
- `PO-Revision-Date: 2025-06-03 16:32+0200`
- `Last-Translator: Frédéric Marchal <fmarchal@perso.be>`
- `Language-Team: French <traduc@traduc.org>`
- `Language: fr`
- `Content-Type: text/plain; charset=UTF-8`
- `Plural-Forms: nplurals=2; plural=(n >= 2);`

These fields are consumed by gettext tooling (`msgfmt`, `msgmerge`) and by runtime locale loading.

### 2) Entry Schema (Data API)
Per-entry structure visible in this chunk:
- Source references: `#:` + `file:line` tuples (e.g., `arrayfunc.c:63`)
- Optional flags: `#, c-format`
- Singular entries: `msgid` + `msgstr`
- Plural entries: `msgid`, `msgid_plural`, `msgstr[0]`, `msgstr[1]`
- Obsolete entries: prefixed with `#~`

### 3) Placeholder/Format Contract
Many entries are marked `c-format` and include C-style placeholders (`%s`, `%c`, etc.). Translation must preserve placeholder count/order/compatibility with source format expectations.

## Quantitative Snapshot (Within This Chunk Only)
- Parsed line count: `6479`
- Parsed character count (UTF-8 decoded): `257540`
- Unicode replacement char detected: `False` (no decode corruption in this range)
- Block-like entry groups (blank-line split): `717`
- `msgid` occurrences: `613`
- `msgstr` occurrences: `612`
- Obsolete `#~ msgid` occurrences: `104`
- Entries with `c-format` flag: `246`
- Source reference lines (`#:`): `621`
- Plural-form entries detected: `1`
- Likely untranslated active entries (`msgstr` empty heuristic): `0`

Notes:
- The `msgid`/`msgstr` count difference is expected because plural entries use indexed `msgstr[n]` forms instead of plain `msgstr`.

## Control Flow / Runtime Role
This file is localization data, not executable logic, but it participates in runtime behavior as follows:
1. Bash emits an English message key (`msgid`) from C sources.
2. gettext resolves locale (`fr`) and loads compiled message catalog (`.mo`) derived from this PO.
3. Matching `msgid` lookup returns localized `msgstr`.
4. For pluralized messages, plural selection uses header rule `plural=(n >= 2)`.
5. For `c-format` entries, translated text is used by C format functions; placeholder integrity is required.

## Dependencies and Coupling
- Primary ecosystem dependency: GNU gettext PO/MO toolchain semantics.
- Strong coupling to Bash source message keys and references in files including (top observed by frequency in this chunk):
  - `builtins.c` (154 refs)
  - `siglist.c` (43)
  - `variables.c` (40)
  - `builtins/common.c` (39)
  - `jobs.c` (37)
  - `subst.c` (36)
  - `parse.y` (29)
  - `expr.c` (28)
  - `shell.c` (26)
- These references are informational for translators; runtime lookup keys are the `msgid` strings.

## Risks Identified
1. Format-string fragility:
- `246` `c-format` entries imply substantial risk if placeholder tokens diverge from source expectations.

2. Chunk-boundary truncation risk for analysis:
- This chunk ends mid-line/mid-entry (obsolete section). Any conclusions about final catalog closure require chunk `00002`.

3. Obsolete-entry maintenance risk:
- `#~` entries can become stale/noisy and may hinder manual review if not periodically pruned.

4. Mixed punctuation/typography consistency:
- French guillemets and spacing are used; consistency is generally good, but catalog-scale manual edits can introduce subtle typographic drift.

## Unresolved Cross-Chunk References
The following cannot be fully resolved within this byte range and must be confirmed in chunk `00002`:
- Completion of final truncated obsolete entry beginning with:
  - `#~ msgid ""`
  - `#~ "Create a simple command invoked by NAME`
- Whether additional obsolete/active entries exist after this boundary.
- Final file termination integrity (balanced entry boundaries and expected newline at EOF).

## Integrity Observations (This Chunk)
- Starts cleanly with header and active entries.
- No UTF-8 decode replacement artifacts in analyzed bytes.
- First source reference in chunk: `#: arrayfunc.c:63`
- Last source reference visible in chunk: `#: builtins.c:2143`
- Last line in chunk is truncated text of an obsolete string, confirming cross-chunk continuation.
