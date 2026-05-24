## CHUNK: `sources/gaming/wine/po/nl.po` (bytes `0-262144`, chunk `00001/00003`)

### Purpose
This chunk is the Dutch (`nl`) gettext catalog for Wine UI/resources. It maps English source strings (`msgid`) to Dutch translations (`msgstr`) used across many Wine DLLs/programs (control panels, dialogs, installer text, errors, codecs, crypto UI, MSI flows, etc.).

### Important symbols/configuration
- PO header metadata is present:
  - `Project-Id-Version: Wine`
  - `PO-Revision-Date: 2025-11-29`
  - `Language: nl`
  - UTF-8 content.
- Core PO constructs in heavy use:
  - `msgid` / `msgstr`
  - source refs via `#:` (e.g., `dlls/...rc`, `...mc`)
  - contextual translation via `msgctxt`
  - quality markers like `#, fuzzy`
- Formatting-sensitive tokens appear frequently:
  - printf-style/placeholders: `%s`, `%d`, `%1!u!`, `%1`, etc.
  - escaped newlines `\n`
  - keyboard accelerators using `&`
  - embedded HTML anchors in installer messages.

### Dependencies
- Depends on Wine resource/message sources (`*.rc`, `*.mc`) listed in `#:` comments.
- Consumed by gettext/localization build/runtime tooling in Wine.
- Must stay format-compatible with Windows-style resource strings and message tables.

### Integration role
- Acts as a cross-cutting localization layer for many subsystems (UI shell, network, printing, MSI, crypto/cert, scripting errors, media foundation, joystick/game controller UI).
- Enables Dutch UI consistency across both Wine programs and DLL-hosted dialogs.

### Risks observed in this chunk
- Multiple `#, fuzzy` entries indicate potentially outdated/inexact translations.
- Some untranslated entries (`msgstr ""`) are visible (e.g., `iyuv_32`, several `msxml3` lines).
- High placeholder/markup risk: mistranslating `%...` or `&` can break runtime formatting or shortcuts.
- Terminology consistency risk across very large domain spread (security, installer, media, networking).
- Chunk ends mid-content (`d...`), so completeness/consistency cannot be judged yet.

### Study notes
- Prioritize QA on:
  - fuzzy/untranslated entries
  - placeholder parity (`msgid` vs `msgstr`)
  - accelerator-key collisions in dialogs.
- In later chunks, verify whether missing translations here are completed and whether style/terminology is normalized across modules.
