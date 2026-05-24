# Research: sources/gaming/wine/po/lt.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/po/lt.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/po/lt.po/chunk-591792d0ed82-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/po/lt.po/chunk-591792d0ed82-00002-of-00003_research.md` |
| 3 | 524288-566954 | `Docs/researches/chunks/sources/gaming/wine/po/lt.po/chunk-591792d0ed82-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-591792d0ed82-00001-of-00003`

## `sources/gaming/wine/po/lt.po` (chunk `00001-of-00003`)

**Purpose**
- Lithuanian (`lt`) gettext catalog for Wine UI/resource/error strings.
- Maps English `msgid` values from Wine resource/message files (`.rc`, `.mc`, `common.ver`) to Lithuanian `msgstr`.

**Important symbols / configuration**
- PO header defines locale metadata and maintenance info:
  - `Language: lt`, `PO-Revision-Date: 2026-05-04`, translator/team fields, UTF-8 encoding.
- Source mapping comments (`#:`) tie each entry to concrete modules (e.g., `dlls/comdlg32`, `dlls/cryptui`, `dlls/kernelbase/winerror.mc`, `programs/*`).
- Uses gettext-sensitive constructs that must stay structurally intact:
  - Positional/typed placeholders: `%s`, `%d`, `%1!d!`, `%1!s!`, etc.
  - Access-key markers: `&File`, `&Open` style mnemonics.
  - `msgctxt` disambiguation (`hotkey`, `Saturation`, certificate contexts, etc.).
  - Escaped newlines and punctuation in multiline messages.
- This chunk contains large coverage of control-panel dialogs, common dialogs, crypto/certificate UI, installer flow, input/game controller UI, and many `winerror` messages.

**Dependencies**
- Depends on Wine’s i18n/gettext pipeline and resource loaders consuming translated strings from many DLL/program resource definitions.
- Tightly coupled to upstream source string stability in referenced `.rc`/`.mc` files.

**Integration role**
- Acts as a cross-cutting localization layer for Wine runtime UX in Lithuanian.
- Influences end-user clarity in critical flows: install/uninstall, certificate trust/import/export, printing, networking/auth dialogs, and system error reporting.

**Risks**
- High placeholder-risk surface: any mismatch in format specifiers or positional tokens can cause runtime formatting errors.
- Mnemonic (`&`) collisions likely across dense dialog sets; can reduce keyboard accessibility/usability.
- Terminology consistency risk across security/crypto/networking domains due very broad module coverage.
- Chunk is partial (ends mid-entry), so completeness/plural handling/fuzzy state cannot be concluded from this slice alone.

**Study notes**
- In next chunks, verify:
  - Presence/quality of `Plural-Forms` header and pluralized entries.
  - Placeholder parity (`msgid` vs `msgstr`) and unchanged specifier ordering.
  - Untranslated/fuzzy markers and consistency of repeated core terms (certificate, trust, publisher, key, store).
  - Any broken multiline strings or truncated entries at chunk boundaries.

### Chunk 2: `chunk-591792d0ed82-00002-of-00003`

## `sources/gaming/wine/po/lt.po` (chunk `262144-524288`, part 2 of 3)

**Purpose**
- This chunk is a Lithuanian localization catalog for Wine, mapping English UI/resource strings (`msgid`) to Lithuanian (`msgstr`) across many DLL/program resources.

**Important symbols/configuration**
- PO primitives used heavily: `msgid`, `msgstr`, and `msgctxt` (for disambiguation like units, display names, accelerators).
- Source linkage via `#:` comments (e.g., `dlls/shell32/shell32.rc`, `programs/cmd/cmd.rc`) ties each translation to a specific resource string.
- Formatting tokens must stay exact: `%s`, `%1`, `%1!u!`, `\n`, `\t`, `%%`, and mnemonic markers like `&` in menu labels.
- Contains large command-help blocks (`cmd`, `reg`, `regedit`, `start`) where line structure is part of UI behavior.

**Dependencies**
- Depends on upstream Wine resource/message files (`*.rc`, `*.mc`) and gettext-style tooling during build/runtime.
- Runtime correctness depends on placeholder compatibility with Wine formatting/parsing logic.

**Integration role**
- Provides Lithuanian UI text for core subsystems: shell, explorer, task manager, registry tools, console host, networking tools, installers, timezone labels, scripting/runtime errors, etc.
- Serves as user-facing text layer; does not change code flow but affects UX clarity and perceived correctness.

**Risks observed in this chunk**
- Placeholder/mnemonic drift risk is high due many formatted strings and accelerator keys.
- Likely semantic translation errors exist, e.g.:
  - `Central Time (US & Canada)` shows `(UTC-08:00)` in translation while source is `(UTC-06:00)`.
  - `&Save Video As...` translated as saving a picture (`paveikslą`), suggesting copy/meaning mismatch.
- Long help text blocks are fragile: wrapping/punctuation changes can break readability or expected console formatting.

**Study notes**
- Validate with automated checks for format specifier parity and newline/tab parity.
- Review `msgctxt` entries carefully; identical `msgid` can require different translations by context.
- Prioritize QA on timezone rows, command help, and menu accelerators (`&`) where user-visible defects are most likely.

### Chunk 3: `chunk-591792d0ed82-00003-of-00003`

### [sources/gaming/wine/po/lt.po](/home/sansha/Github/learn_archlinux/sources/gaming/wine/po/lt.po) (chunk `00003-of-00003`)
- **Purpose:** Lithuanian (`lt`) gettext catalog for Wine user-facing strings, covering late-file entries for many built-in programs (`uninstaller`, `winecfg`, `winedbg`, `winefile`, `winemine`, `winhlp32`, `wmic`, `wordpad`, `xcopy`, etc.).
- **Important symbols/configuration:** Uses standard PO constructs (`msgid`, `msgstr`, `msgctxt`, `#:` source refs). This chunk includes many format-sensitive tokens: `%s`, `%1`, `%1!d!`, escaped newlines `\n`, tab markers `\t`, mnemonic markers `&`, and command literals (`--help`, `--list`, `--remove`, `/Y`, `/-Y`).
- **Dependencies:** Tied to Wine `.rc` resource strings and gettext localization tooling; runtime behavior depends on exact placeholder and accelerator preservation in translated text.
- **Integration role:** Provides localized UI/menu/CLI/error/help text across core Wine utilities and compatibility tools; impacts both GUI dialogs and terminal outputs.
- **Risks:** Placeholder or escape-sequence drift can break output formatting; mistranslated command/option literals can mislead users; accelerator key collisions (`&`) can reduce keyboard usability; context-sensitive short labels (`F/D`, units, alignment keys) are prone to semantic mismatch.
- **Study notes:** This tail chunk is heavy on operational text (configuration dialogs, error reporting, copy/help syntax). Priority review areas are token fidelity, keyboard mnemonics, and consistency of technical terminology across programs.
