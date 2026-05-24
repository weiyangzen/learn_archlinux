# Research: sources/gaming/wine/po/si.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/po/si.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/po/si.po/chunk-5baeb45af05a-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/po/si.po/chunk-5baeb45af05a-00002-of-00003_research.md` |
| 3 | 524288-593681 | `Docs/researches/chunks/sources/gaming/wine/po/si.po/chunk-5baeb45af05a-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5baeb45af05a-00001-of-00003`

### `sources/gaming/wine/po/si.po` (chunk `00001/00003`)

**Purpose**
- Sinhala (`si`) localization catalog for Wine, mapping English `msgid` UI/error strings to Sinhala `msgstr`.
- Covers broad Wine surface area: control panels, common dialogs, networking/auth dialogs, installer flows, joystick/game controller UI, cryptography/certificate UIs, and large Windows error-message sets (`winerror.mc`, `mferror.mc`).

**Important symbols / configuration**
- PO header metadata defines translation behavior and provenance:
  - `Project-Id-Version: Wine`
  - `Language: si`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses standard gettext constructs:
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation
  - `#, fuzzy` markers (needs review)
  - source references like `#: dlls/...rc:...`
- Contains format-sensitive strings:
  - C-style (`%s`, `%d`)
  - Windows-style positional format (`%1!u!`, `%2!lu!`)
  - MSI template placeholders (`[1]`, `[2]`)
  - Accelerator markers (`&Open`, `(&C)`), plus embedded HTML links in some messages.

**Dependencies**
- Depends on gettext PO processing (`msgfmt`/merge workflow) and Wine’s resource/message compilation pipeline.
- Tied to many Wine modules via referenced `.rc` and `.mc` files; translations are consumed by those components at runtime.

**Integration role**
- Provides localized text for dialogs, wizard steps, prompts, and error/status messages across numerous subsystems.
- Acts as a cross-cutting language layer rather than module logic; correctness directly affects UX clarity and operability.

**Risks observed in this chunk**
- Multiple untranslated entries (`msgstr ""`) and many `fuzzy` entries indicate incomplete/uncertain localization.
- Placeholder-rich strings raise format-safety risk if token order/type changes in translation.
- Hotkey marker mismatches (`&`) can create shortcut collisions or missing accelerators.
- Terminology consistency risk is high because this chunk spans security, printing, installer, networking, and low-level error domains.
- Chunk ends mid-entry (`msxml3/msxml.mc`), so validation must consider full file.

**Study notes**
- Treat this as partial-file analysis; verify against chunks `00002/00003` and `00003/00003`.
- Run gettext validation checks (format + syntax) on full file before relying on quality.
- Prioritize review of:
  - `fuzzy` entries
  - empty `msgstr`
  - strings with `%...`, `%n!...!`, `[n]`, and accelerator markers.

### Chunk 2: `chunk-5baeb45af05a-00002-of-00003`

## `sources/gaming/wine/po/si.po` (chunk `00002/00003`)

### Purpose
Sinhala (`si`) gettext catalog for Wine user-facing strings. This chunk localizes UI text, diagnostics, help text, and error messages across many Wine DLLs/programs (e.g., `msxml3`, `ole*`, `shell32`, `tzres`, `cmd`, `reg`, `regedit`, `notepad`, `winmm`, `wininet`).

### Important symbols/configuration seen
- `msgid` / `msgstr`: source English string and Sinhala translation.
- `#, fuzzy`: translation marked as approximate/outdated; needs review before considered reliable.
- `msgctxt`: disambiguation context (e.g., `"object state"`, timezone name constraints).
- Source mapping comments (`#: dlls/...rc`, `...mc`): ties each string to a specific resource/message file.
- Format/control tokens that must be preserved exactly:
  - Positional/typed placeholders: `%1`, `%1!u!`, `%s`, `%d`, `%x`
  - Escapes/newlines/tabs: `\n`, `\t`
  - Menu accelerators: `&`
- Many empty `msgstr ""` entries indicate untranslated content in this slice.

### Dependencies
- Upstream Wine resource/message definitions (`*.rc`, `*.mc`) are the canonical sources.
- GNU gettext tooling/PO workflow (merge/update/compile) is implied by PO structure.
- Runtime consumers are Wine components that load localized resources.

### Integration role
This file is a cross-cutting localization layer: one PO file feeds strings for shell UI, command tools, COM/OLE dialogs, networking/security warnings, timezone labels, scripting/runtime errors, etc. A bad translation here affects UX consistency across many subsystems.

### Risks
- Placeholder corruption risk (crashes, wrong output, formatting bugs).
- `fuzzy` entries can drift semantically from updated English `msgid`.
- Untranslated strings degrade locale completeness.
- Accelerator collisions (`&`) can break keyboard navigation.
- Long/help strings are sensitive to wrapping and readability in constrained dialogs.
- Terminology inconsistency across modules (same concept translated differently).

### Study notes
- High-density domains in this chunk:
  - XML parser diagnostics (`msxml3`).
  - Shell/file-management prompts (`shell32`, `shdoclc`).
  - Time zone naming (`tzres`) with many new geopolitical entries.
  - CLI help/error text (`cmd`, `reg`, `regedit`, `taskkill`, etc.).
- Good review strategy: prioritize `fuzzy` + empty `msgstr`, then validate all placeholder/escape fidelity, then harmonize recurring technical terms across modules.

### Chunk 3: `chunk-5baeb45af05a-00003-of-00003`

## `sources/gaming/wine/po/si.po` (chunk `5baeb45af05a-00003-of-00003`)

- **Purpose**
  - Sinhala (`si`) gettext catalog segment for Wine UI/CLI strings.
  - Maps English `msgid` values from many Wine `.rc` resources to localized `msgstr` values.

- **Important symbols / configuration seen**
  - Core PO constructs: `msgid`, `msgstr`, `msgctxt`, source refs (`#:`), and `#, fuzzy`.
  - Many accelerator/menu strings with hotkeys (`&`, `\tCtrl+...`) and context-specific accelerator entries (for example `msgctxt "accelerator ..."`) that must remain structurally correct.
  - Format placeholders appear in several styles: `%d`, `%s`, `%1!u!`, `%3d%%`; translation must preserve placeholder semantics/order.
  - This chunk heavily covers resources for:
    - `tasklist`, `taskmgr`, `timeout`, `uninstaller`, `view`
    - `wineboot`, `winecfg`, `wineconsole`, `winedbg`, `winefile`
    - `winemine`, `winhlp32`, `wmic`, `wordpad`, `write`, `xcopy`

- **Dependencies**
  - Upstream resource definitions in `programs/*/*.rc` (referenced by `#:` comments).
  - Wine i18n/gettext build pipeline that compiles PO entries into runtime localization assets.
  - Runtime UI/console code that expects exact token/hotkey/placeholder compatibility.

- **Integration role**
  - Provides Sinhala text for dialogs, warnings, menus, help/usage output, and status labels across many Wine tools.
  - Acts as a cross-cutting localization layer shared by both GUI programs (e.g., `winecfg`, `taskmgr`, `wordpad`) and console tools (e.g., `xcopy`, `wmic`, `timeout`).

- **Risks / quality concerns in this chunk**
  - Numerous empty `msgstr ""` entries indicate untranslated strings; user-visible English fallback likely remains.
  - `#, fuzzy` entries suggest potentially stale or low-confidence translations after source-string changes.
  - High breakage risk if translators alter/remap format tokens or accelerator markers incorrectly.
  - Large help/usage blocks (notably `xcopy`) are partially translated and easy to drift from actual supported flags.
  - Mixed terminology consistency risk across modules (same concept translated differently).

- **Study notes / follow-up**
  - Validate placeholder integrity (`msgfmt --check-format`) and keyboard accelerator conflicts in Sinhala UI.
  - Audit all `fuzzy` and empty entries in this file before release-quality localization.
  - Cross-check long command help text (`xcopy`, `uninstaller`) against current implementation to avoid doc/runtime mismatch.
  - Review earlier chunks for PO header metadata (plural forms, charset, translator comments) since this chunk is a tail segment only.
