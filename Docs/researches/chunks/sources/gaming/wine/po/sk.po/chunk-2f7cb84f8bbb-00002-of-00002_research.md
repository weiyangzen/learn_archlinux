## CHUNK: `sources/gaming/wine/po/sk.po` (bytes 262144–466731)

**Purpose**
- Slovak gettext catalog segment for Wine UI/resource strings.
- Maps English `msgid` text from many Wine modules (`dlls/*`, `programs/*`) to Slovak `msgstr`.
- This chunk is the later half of the file and includes time zones, shell/UI menus, CLI help text, errors, and warnings.

**Important Symbols / Configuration**
- `msgid` / `msgstr`: source text vs localized text.
- `#, fuzzy`: translation is provisional/outdated; should not be trusted as final.
- `msgctxt "maximum 31 characters"`: strict length context (notably timezone labels); affects truncation/UI fit risk.
- Source references `#: path:line` tie each string to concrete resource files (`.rc`, `.mc`).
- Accelerator markers (`&`, `\tCtrl+...`) and formatting tokens (`%1`, `%1!u!`, `%08x`, `\n`) must be preserved exactly.
- Many entries still have empty `msgstr ""` (untranslated in this locale snapshot).

**Dependencies**
- Depends on Wine resource/message definitions in referenced files (e.g., `dlls/tzres/tzres.rc`, `programs/cmd/cmd.rc`, `programs/reg/reg.rc`).
- Uses gettext-style PO tooling and Wine’s localization build flow.
- Runtime dependency: Wine UI/CLI components load these translations when locale is Slovak.

**Integration Role**
- Central localization layer spanning many subsystems: timezone picker, WinINet/URLMon security dialogs, VBScript/runtime errors, multimedia errors, registry tools, task manager, winecfg, notepad/wordpad/progman, etc.
- Ensures consistent Slovak UX across GUI dialogs and command-line tools.
- Impacts both display text and interactive prompts (yes/no/all keys, confirmation dialogs, help pages).

**Risks**
- High untranslated surface (`msgstr ""`) causes mixed-language UX.
- Fuzzy mis-mappings are visible (e.g., unrelated fallback like “Dátum a čas” for timezone names), risking incorrect semantics.
- Placeholder/format-token breakage risk if translators alter `%` patterns or escapes.
- Keyboard accelerator conflicts (`&`) can break menu usability.
- Length-constrained timezone labels may overflow if translated too long.
- Security- and error-related strings (certificate warnings, install prompts, registry/taskkill errors) need high accuracy to avoid user misinterpretation.

**Study Notes**
- Prioritize cleanup of `fuzzy` + empty entries in high-impact areas:
  - Security dialogs (`urlmon`, `wininet`)
  - Admin/diagnostic CLI (`cmd`, `reg`, `regedit`, `taskkill`, `xcopy`)
  - Core desktop UX (`user32`, `taskmgr`, `winecfg`, `notepad`)
- Validate preserved tokens/accelerators with automated checks before merging.
- For timezone block, verify consistency of standard/daylight naming and adherence to 31-char context.
