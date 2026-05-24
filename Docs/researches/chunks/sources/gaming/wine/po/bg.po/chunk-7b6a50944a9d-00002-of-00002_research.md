## CHUNK Notes — `sources/gaming/wine/po/bg.po` (chunk-7b6a50944a9d-00002-of-00002)

**Purpose**
- This chunk is a Bulgarian (`bg`) gettext catalog segment for Wine UI/resources, mapping English `msgid` strings to localized `msgstr` values.
- It covers many subsystems: timezone display names (`dlls/tzres`), security/network dialogs (`urlmon`, `wininet`), scripting/runtime errors (`vbscript`), shell tools (`cmd`, `reg`, `regedit`, `xcopy`, etc.), and GUI apps (Notepad, Task Manager, Winecfg, Winefile, Wordpad, etc.).

**Important symbols/configuration**
- Core PO fields used here: `msgid`, `msgstr`, `msgctxt`, source refs (`#:`), and quality marker `#, fuzzy`.
- `msgctxt` is used for disambiguation and constraints, e.g. `"maximum 31 characters"` (timezone labels) and key contexts like `"Yes key"`, `"No key"`, `"All key"`, accelerator contexts.
- Many entries preserve format placeholders (`%1`, `%1!u!`, `%08x`, `%s`, `\n`) that must remain structurally intact in translation.
- A large number of entries in this chunk are untranslated (`msgstr ""`) or still fuzzy, indicating incomplete localization status.

**Dependencies**
- Depends on string extraction from many Wine resource/message files (`*.rc`, `*.mc`) across `dlls/` and `programs/`.
- Depends on runtime/resource loaders honoring context and accelerator mappings; translated text must stay compatible with caller formatting and UI constraints.

**Integration role**
- Serves as a central localization layer for Bulgarian across Wine components, affecting both GUI menus/dialogs and CLI help/error output.
- Timezone naming blocks suggest integration with timezone resource presentation where max-length constraints are critical.

**Risks**
- Untranslated/fuzzy entries can cause mixed-language UX.
- Placeholder/escape corruption risk in long help and error strings (`cmd`, `reg`, `xcopy`, etc.) can break runtime formatting.
- Accelerator/key context mismatches can create shortcut conflicts or wrong prompt keys.
- Length-limited contexts (e.g., timezone names) risk truncation/overflow if translated too literally.

**Study notes**
- Prioritize review of high-impact operational text: security prompts, registry/cmd help/errors, and destructive confirmations.
- Validate all fuzzy entries and empty `msgstr` in this chunk.
- Run localization QA checks for placeholder parity and accelerator uniqueness.
- File under analysis: [bg.po](/home/sansha/Github/learn_archlinux/sources/gaming/wine/po/bg.po).
