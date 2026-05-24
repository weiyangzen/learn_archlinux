# Research: sources/gaming/wine/po/ast.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/po/ast.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/po/ast.po/chunk-2a642251be55-00001-of-00002_research.md` |
| 2 | 262144-522948 | `Docs/researches/chunks/sources/gaming/wine/po/ast.po/chunk-2a642251be55-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2a642251be55-00001-of-00002`

### `sources/gaming/wine/po/ast.po` (CHUNK: bytes 0–262144 of 2)

**Purpose**
- Asturian (`ast`) localization catalog for Wine UI/resources and error text.
- Maps English `msgid` strings from many Wine modules (`*.rc`, `*.mc`, etc.) to Asturian `msgstr`.

**Important symbols/configuration**
- PO header metadata is present: project/version, translator/team, charset UTF-8.
- `Plural-Forms: nplurals=2; plural=n != 1;` defines Asturian plural rule.
- Standard gettext constructs appear: `msgid`, `msgstr`, `msgctxt`, source refs (`#:`), and `#, fuzzy`.
- Many parameterized strings use format tokens (`%s`, `%1!u!`, `%1!d!`, `%1`) that must stay structurally correct.
- This chunk includes broad domains: shell/UI dialogs, installer flows, certificate UI, printing, joystick/game controller text, scripting/runtime errors, timezone names.

**Dependencies**
- Depends on Wine source message extraction from referenced files (e.g., `dlls/*/*.rc`, `dlls/*/*.mc`, `programs/*/*.rc`).
- Depends on gettext/msgfmt-style tooling and Wine localization loading path.
- Tight coupling to resource IDs/order from upstream Wine message catalogs.

**Integration role**
- Acts as a central language pack segment enabling Asturian UI across core subsystems (`shell32`, `comdlg32`, `cryptui`, `kernelbase` errors, `msi`, `inetcpl`, etc.).
- Affects user-visible dialogs, warnings, status text, and system error output consistency.

**Risks observed in this chunk**
- Multiple untranslated entries (`msgstr ""`) remain.
- Many `#, fuzzy` entries indicate uncertain/outdated translations.
- High risk of placeholder breakage in translated strings with complex tokens.
- Potential content mismatch in at least one HTML-link translation (Gecko installer note shows inconsistent `href` target text/link pairing), which can mislead users.
- Terminology/style inconsistency likely due to mixed completion levels across modules.

**Study notes**
- Prioritize QA on fuzzy/untranslated items and all strings with placeholders.
- Validate semantic correctness for security/installer/certificate dialogs first (high user impact).
- Run automated checks (`msgfmt --check-format`) and manual spot checks in modules heavily represented here (`comdlg32`, `shell32`, `cryptui`, `kernelbase`).
- Since this is chunk 1/2, final quality assessment should wait for the remaining bytes.

### Chunk 2: `chunk-2a642251be55-00002-of-00002`

## `sources/gaming/wine/po/ast.po` (chunk `00002-of-00002`)

- **Purpose**
  - Asturian (`ast`) gettext catalog for Wine UI/resource strings.
  - This chunk is the latter half of the file, covering timezone labels (`tzres`) plus many DLL/program UI/error/help strings (`urlmon`, `user32`, `vbscript`, `winmm`, `regedit`, `taskmgr`, `winecfg`, `xcopy`, etc.).

- **Important symbols/configuration**
  - `msgid` = source English string, `msgstr` = Asturian translation.
  - `#:` points to originating `.rc`/`.mc` file and line(s), enabling traceability to resource owners.
  - `msgctxt` disambiguates same text in different contexts (examples: `"maximum 31 characters"`, accelerator contexts, Yes/No keys).
  - `#, fuzzy` marks uncertain/outdated translations.
  - Some entries have empty `msgstr` (untranslated), so runtime may fall back to source text.
  - Format placeholders are heavily used (`%1`, `%08x`, `%1!u!`, `%s`) and must stay structurally intact.
  - UI mnemonic markers (`&`) and key hints (`\tCtrl+...`) are present and must be preserved correctly.

- **Dependencies**
  - Depends on GNU gettext-style tooling (`po` parsing/validation/compilation).
  - Consumes strings defined in Wine resource/message sources (`*.rc`, `*.mc`) across many modules.
  - Indirectly tied to Wine’s locale loading/resource lookup at runtime.

- **Integration role**
  - Central localization layer for Asturian across broad Wine surface area: dialogs, warnings, command help text, network/registry/tools, debugger, shell utilities.
  - Timezone section (`tzres`) shows strict length-constrained names for UI compatibility.

- **Risks**
  - **Placeholder mismatch risk** can cause malformed output or runtime formatting issues.
  - **Mnemonic collisions/missing `&`** degrade keyboard navigation.
  - **Fuzzy/untranslated strings** create mixed-language UX.
  - **Length-constrained timezone names** may overflow/truncate if edited without respecting context.
  - Terminology inconsistency across modules is visible and can reduce UX coherence.

- **Study notes**
  - Validate with gettext checks (`msgfmt --check-format`) before accepting edits.
  - Prioritize resolving `fuzzy` and empty `msgstr` entries in high-visibility modules (`user32`, `notepad`, `taskmgr`, `winecfg`).
  - When updating source strings upstream, re-sync this catalog carefully to avoid stale references and broken accelerators.
