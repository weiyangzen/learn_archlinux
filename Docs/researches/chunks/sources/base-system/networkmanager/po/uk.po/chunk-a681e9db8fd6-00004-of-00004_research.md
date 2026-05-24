## CHUNK Notes — `sources/base-system/networkmanager/po/uk.po` (bytes `786432-791835`)

### Purpose
This chunk is part of the Ukrainian gettext catalog for NetworkManager, specifically user-visible strings for `nmtui` flows (connect, edit, hostname, radio, and main menu/CLI usage).

### Important symbols / configuration
- Gettext pairs: `msgid` (source English) → `msgstr` (Ukrainian translation).
- Source references indicate where strings are used:
  - `src/nmtui/nmtui-connect.c` (activation/deactivation/status/errors)
  - `src/nmtui/nmtui-edit.c` (create/delete/edit connection prompts)
  - `src/nmtui/nmtui-hostname.c` (set hostname UI/results)
  - `src/nmtui/nmtui-radio.c` (hardware/software radio toggles)
  - `src/nmtui/nmtui.c` (menu labels, usage, argument parsing, NM contact errors)
- `c-format` flags appear on formatted strings and must preserve placeholders like `%s`.

### Dependencies
- GNU gettext toolchain (`.po` → compiled `.mo`).
- `nmtui` runtime localization path in NetworkManager.
- External tool mention: `openconnect` appears in error text and likely in VPN activation flow messaging.

### Integration role
- Provides localized terminal UX for NetworkManager’s text UI.
- Directly affects operational prompts and error handling visibility for Ukrainian users.
- Mapped by exact `msgid`; any upstream source string changes can invalidate matching.

### Risks
- Placeholder integrity risk on `c-format` lines (`%s` must remain correct and ordered).
- Terminology consistency risk across similar verbs (`Activate`/`Deactivate`, “active” states).
- Chunk starts mid-string (leading corrupted/truncated bytes in provided excerpt), so local continuity should be verified in full file.
- No plural-form or header context visible in this chunk; cannot validate locale metadata here.

### Study notes
- Cross-check this section with `msgfmt --check-format` to catch formatting issues.
- Review consistency for key nouns/verbs used repeatedly in TUI navigation and connection lifecycle.
- If doing upstream sync work, prioritize strings tied to `nmtui-connect.c` and `nmtui.c` since they are high-frequency user touchpoints.
