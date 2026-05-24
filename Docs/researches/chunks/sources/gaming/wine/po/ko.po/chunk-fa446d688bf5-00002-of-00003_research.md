## `sources/gaming/wine/po/ko.po` (CHUNK `fa446d688bf5-00002-of-00003`)

### Purpose
This chunk is part of Wine’s Korean gettext catalog, mapping English UI/error strings (`msgid`) to Korean (`msgstr`) for many DLL/program resources. It localizes dialogs, menus, help text, and runtime errors across shell, networking, scripting, registry, console, and system tools.

### Important symbols/configuration seen
- `msgid` / `msgstr`: core translation pairs.
- `msgctxt`: disambiguation and constraints, e.g.:
  - unit contexts (`"unit: pixels"`, `"unit: dots/inch"`),
  - width constraints (`"maximum 31 characters"` for timezone names),
  - semantic contexts (`"recycle bin"`, `"window"`).
- `#, fuzzy`: marks uncertain/outdated translations; multiple appear in `vbscript.rc` and `wscript.rc`.
- Resource-origin comments (`#: dlls/...rc:line`, `programs/...rc:line`) tie strings to exact modules.
- Windows format placeholders and special tokens:
  - `%1`, `%2`, `%d`, `%s`, `%1!u!`, `%1!04x!`, `%t`
  - escaped newlines (`\n`), tabs (`\t`)
  - menu accelerators (`&File`, `(&X)` patterns in Korean strings).

### Dependencies
- Depends on Wine resource/message definitions (`*.rc`, `*.mc`) as source keys.
- Uses gettext PO tooling conventions; correctness depends on format-spec compatibility between `msgid` and `msgstr`.
- Runtime/UI layers consuming these strings include many modules in this chunk: `shell32`, `shdoclc`, `user32`, `urlmon`, `wininet`, `winmm`, `wldap32`, `cmd`, `reg`, `regedit`, `notepad`, `taskmgr`, etc.

### Integration role
- Acts as a cross-cutting localization layer: one PO file supplies Korean text for numerous independent components.
- Helps preserve Windows-like UX in Wine by localizing standard dialogs (file ops, security prompts, registry tools, CLI help, task manager labels, timezone names).

### Risks observed in this chunk
- `fuzzy` entries indicate potential mistranslation/staleness.
- High placeholder density (`%1!u!`-style) creates format-mismatch risk if tokens are altered.
- Context-sensitive duplicates (`msgid` reused in many modules) can be wrong without `msgctxt`.
- UI constraints (notably timezone `"maximum 31 characters"`) risk truncation/overflow in Korean.
- Chunk boundary artifacts are visible (garbled start, truncated end `&Imag`), so validation requires full-file view.

### Study notes
- Prioritize QA on:
  - all `#, fuzzy` entries,
  - placeholder parity (`msgfmt --check-format`-style validation),
  - constrained-length timezone labels,
  - accelerator key collisions in menus.
- This chunk strongly suggests broad legacy coverage; consistency checks across `cmd/reg/regedit/taskmgr/notepad` terminology will likely yield quality gains.
