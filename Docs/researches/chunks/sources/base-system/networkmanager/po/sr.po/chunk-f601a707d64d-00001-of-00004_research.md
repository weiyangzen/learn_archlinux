## `sources/base-system/networkmanager/po/sr.po` (chunk `f601a707d64d-00001-of-00004`)

### Purpose
This chunk is a Serbian (`Language: sr`) gettext PO catalog for NetworkManager UI/CLI/policy strings. It localizes user-facing text across daemon errors, validation messages, device/connection type names, and `nmcli`/`nmtui` prompts.

### Important symbols and configuration
- PO header metadata is present and important for tooling/runtime:
  - `POT-Creation-Date: 2026-03-12`
  - `PO-Revision-Date: 2026-03-20`
  - `Plural-Forms: nplurals=4; ...`
  - `Content-Type: text/plain; charset=UTF-8`
- Core gettext constructs used throughout:
  - `msgid` / `msgstr`
  - `msgctxt` (e.g., connection-id fallback context)
  - flags like `#, c-format` for printf-style placeholders.
- Source references (`#:`) map each string to specific upstream files (e.g., `src/core/...`, `src/libnm-core-impl/...`, `src/nmcli/...`, policy file paths), indicating broad coverage of NM subsystems.
- This partial chunk ends mid-entry, so it is not a complete file view.

### Dependencies
- Depends on gettext/msgfmt pipeline (PO -> MO).
- Depends on stability of source `msgid` strings in NetworkManager code and policy templates.
- Runtime dependency is locale selection (`sr`) by tools/components using gettext domains (daemon, libnm, nmcli, nmtui, plugins).

### Integration role
- Provides Serbian localization for:
  - PolicyKit action descriptions/errors.
  - Connection/device labels (Ethernet, Wi-Fi, VLAN, WireGuard, OVS, etc.).
  - Validation/parse errors for settings, keyfiles, IP routing rules, VPN/plugin/crypto flows.
  - Interactive secret prompts and help text in nmcli/nmtui.
- Effect: improves operator usability and debugging for Serbian users without changing behavior.

### Risks
- Placeholder integrity risk (`%s`, `%u`, `%lld`, ordered formats): any mismatch can break output or crash in strict format paths.
- Terminology consistency risk across many subsystems (e.g., “controller/port”, crypto terms, OVS/WireGuard vocabulary).
- Pluralization risk due complex Serbian plural rule (`nplurals=4`).
- Partial-chunk risk: cannot assess untranslated/fuzzy/obsolete entries outside this segment.

### Study notes
- When reviewing/editing, prioritize:
  - `c-format` placeholder parity checks.
  - Consistency of technical terms and script style (Cyrillic-heavy in this chunk).
  - Validation/error strings because they are high-impact for troubleshooting.
- For future diffs, track `POT-Creation-Date` and changed `msgid`s to identify localization drift quickly.
