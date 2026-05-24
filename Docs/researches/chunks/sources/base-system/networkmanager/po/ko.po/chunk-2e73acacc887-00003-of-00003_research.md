## CHUNK Research Notes — `sources/base-system/networkmanager/po/ko.po` (chunk `...00003-of-00003`)

### Purpose
This chunk is a Korean gettext PO segment for NetworkManager CLI/TUI user-facing text. It localizes:
- `nmcli` connection/device/general command help, prompts, errors, and status lines.
- `nmtui` labels, dialogs, connection editor fields, and protocol-specific UI strings.

### Important Symbols / Configuration Signals
- Standard gettext markers: `msgid`/`msgstr`, source refs (`#: src/...`), and translator state flags (`#, fuzzy`).
- Format-sensitive entries: many `#, c-format` strings with placeholders (`%s`, `%d`, `%u`, `%lld`) that must stay structurally aligned.
- Context/plural usage appears:
  - `msgctxt` (e.g., `"nmcli-overview"`, `"Wi-Fi"`, `"seconds"`).
  - `msgid_plural` for count-dependent strings.
- One visible untranslated entry: `nmcli device checkpoint` usage block has empty `msgstr`.
- Large obsolete catalog present (`#~ ...`), indicating retained historical translations not currently active.

### Dependencies
- Depends on gettext tooling/runtime and exact source-string matching from:
  - `src/nmcli/*.c`, `src/nmtui/*.c`.
- Functionally tied to NetworkManager command grammar and option names (must remain exact for usability/help correctness).

### Integration Role
- This file is the Korean localization layer used when `ko` locale is active.
- It directly impacts operator experience for command discovery, troubleshooting, and interactive prompts (including sensitive workflows like Wi-Fi credentials, VPN, checkpoint/reload operations).

### Risks
- `fuzzy` entries may be outdated or semantically wrong if merged without review.
- Placeholder corruption risk in `c-format` strings can cause runtime formatting issues.
- Help-text drift risk: source command behavior may evolve while translation lags (notably newer areas like checkpoint/WireGuard/reload).
- Terminology inconsistency is visible in places, which can mislead users in operational commands.

### Study Notes
- Prioritize review of all `fuzzy` and empty `msgstr` entries in this region.
- Validate `%` placeholder parity against current `msgid`.
- Recheck newly introduced command help blocks (`device checkpoint`, `general reload`, WireGuard-related TUI labels) for completeness and accuracy.
