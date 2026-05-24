## `sources/base-system/networkmanager/po/th.po` (CHUNK `chunk-420f9fbd904c-00001-of-00002`)

### Purpose
Thai gettext catalog for NetworkManager user-facing strings (daemon, nmcli, nmtui, policy prompts, validation/errors). This chunk is a large mid-file slice, not the complete file.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2017-04-21` (translation appears older than template)
  - `Language: th`
  - `Plural-Forms: nplurals=1; plural=0;`
- gettext constructs heavily used:
  - `msgid` / `msgstr`
  - `msgctxt` (context-specific translations)
  - flags like `#, fuzzy` and `#, c-format`
- Many entries have empty `msgstr ""` (untranslated) and many fuzzy mappings.
- Source references (`#:`) span most NM subsystems (`src/core`, `libnm-core`, `libnmc`, `nmcli`, `nmtui`, crypto, VPN, OVS, WireGuard, etc.).

### Dependencies
- gettext toolchain (`xgettext/msgmerge/msgfmt`) and runtime localization via libintl.
- String format safety depends on C format placeholders in `c-format` entries.
- Bound to upstream source string keys: changes in code `msgid`s require PO updates.

### Integration role
- Provides Thai localization layer for:
  - authorization/polkit prompts,
  - connection/device type labels,
  - validation and runtime error messages,
  - nmcli/nmtui interactive text and docs-style property help.
- If missing/invalid, NetworkManager falls back to untranslated English strings.

### Risks
- **Staleness risk:** `PO-Revision-Date` predates many newer strings (e.g., WireGuard/MPTCP-era text), so Thai UX is likely incomplete.
- **Quality risk:** fuzzy entries may be semantically wrong for networking/security prompts.
- **Runtime format risk:** mistranslating/removing `%s/%d/%u` placeholders in `c-format` entries can cause formatting errors.
- **Operational clarity risk:** untranslated security/authentication errors can reduce diagnosability for Thai users.

### Study notes
- This chunk is partial and ends mid-entry (truncated), so final conclusions require chunk 2.
- High-value follow-up checks:
  - `msgfmt --check --statistics po/th.po`
  - count `fuzzy` and empty `msgstr` entries
  - review `c-format` entries for placeholder parity with `msgid`
  - prioritize policy/auth/security/VPN error strings for manual translation QA.
