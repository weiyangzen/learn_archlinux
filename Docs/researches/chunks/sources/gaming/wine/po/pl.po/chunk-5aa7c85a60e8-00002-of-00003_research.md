## CHUNK: `sources/gaming/wine/po/pl.po` (bytes 262144–524288)

- **Purpose**: Polish (`pl`) localization entries for Wine UI/resources, mapping `msgid` (source English) to `msgstr` (Polish) across many DLL/program resource files.
- **Chunk scope**: Mid-file slice covering broad subsystems: OLE dialogs, shell/explorer menus, scanner/TWAIN UI, timezone labels (`tzres`), URL/security prompts, WinINet errors, multimedia (`winmm`), scripting (`vbscript`, `wscript`), CLI help/errors (`cmd`, `reg`, `regedit`, `taskkill`, `tasklist`, `net`, `ipconfig`), and GUI apps (Notepad, Task Manager, OleView, Progman).

- **Important symbols/configuration**:
  - `msgid` / `msgstr` translation pairs.
  - `msgctxt` for disambiguation and constraints (notably `maximum 31 characters` for timezone display names; unit contexts like `dpi`, `%`, `us`).
  - Placeholder formats that must be preserved exactly: `%s`, `%d`, `%1`, `%1!u!`, `%1!04x!`, `%t`, etc.
  - UI accelerator markers (`&`) and keybinding text (`\tCtrl+...`) embedded in localized strings.
  - Escapes and multiline control (`\n`) used heavily in help text and dialog bodies.

- **Dependencies**:
  - Consumes source strings from Wine `.rc` and `.mc` resources referenced in comments (`#: dlls/...`, `programs/...`).
  - Runtime dependency on Wine/Gettext localization loading and each component’s formatter (resource loader, printf-style formatting, command help printers).

- **Integration role**:
  - Central language pack layer for Polish across Wine’s shell, control panels, command tools, diagnostics, networking, registry tools, and applets.
  - Ensures consistency between GUI menus/dialogs and CLI output/help in one locale file.

- **Risks / QA hotspots**:
  - **Format-string mismatch risk**: any altered placeholder/ordering can crash or corrupt runtime output.
  - **Accelerator conflicts**: duplicated or missing `&` mnemonics can reduce keyboard usability.
  - **Length constraints**: `msgctxt "maximum 31 characters"` timezone names can overflow/truncate if exceeded.
  - **Terminology drift**: mixed style across very old/new modules (e.g., shell vs cmd vs regedit wording) can create UX inconsistency.
  - **Chunk boundary caution**: this excerpt ends mid-entry (`programs/taskmgr/taskmgr.rc:305`), so completeness/validity must be checked in full file context.

- **Study notes**:
  - This chunk is a good map of Wine’s localization surface area by subsystem.
  - For validation, prioritize automated checks for placeholder parity and accelerator uniqueness before linguistic polishing.
  - Review high-volume sections (`tzres`, `cmd/reg/regedit/taskmgr`) first; they carry the largest user-visible blast radius.
