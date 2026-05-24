## CHUNK Research Notes: `sources/base-system/networkmanager/po/gl.po` (chunk `...00001-of-00002`)

### Purpose
- This is a GNU gettext PO catalog for **Galician (`gl`)** translations of NetworkManager user-facing strings.
- It localizes messages from many subsystems: daemon/core, `nmcli`, `nmtui`, libnm validation errors, policykit actions, VPN helpers, crypto error paths, and setting documentation text.

### Important symbols/configuration
- PO header metadata is present and operationally important:
  - `Language: gl`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2022-08-15...`
  - `PO-Revision-Date: 2017-04-21...` (notably old)
- Translation units use:
  - `msgid` / `msgstr`
  - `msgctxt` for context-sensitive keys (e.g., `"connection id fallback"`, `"long device name"`)
  - flags like `#, c-format` (format-placeholder-sensitive) and `#, fuzzy` (needs review)
- Source references (`#:`) map each string to exact C sources and templates, aiding traceability.

### Dependencies
- Depends on gettext toolchain and runtime locale loading (`.po` compiled to `.mo`).
- Depends on stability of upstream `msgid` strings from NetworkManager source; changed msgids invalidate prior translations.
- Format correctness depends on matching C `printf` placeholders in translated `msgstr`.

### Integration role
- Provides localized UX across:
  - system policy prompts/actions (`org.freedesktop.NetworkManager.policy`)
  - CLI/TUI states and errors (`nmcli`, `nmtui`)
  - connection/setting validation diagnostics (libnm-core/libnmc)
  - crypto/cert/key parsing failures.
- If untranslated or fuzzy, NetworkManager generally falls back to English for those strings.

### Risks
- High staleness signal: PO revision is much older than POT date; many entries are `fuzzy` or empty `msgstr`.
- Potential runtime quality regressions:
  - untranslated new features (WireGuard, OVS, SR-IOV, MACsec, MPTCP, etc.) showing English in Galician locale
  - misleading fuzzy carry-overs (wrong semantic mapping)
  - `c-format` mismatch risk can break message formatting or trigger warnings.
- This file is data-only (no executable logic), but translation errors directly affect diagnostics and operator comprehension.

### Study notes
- Prioritize QA for:
  - `#, fuzzy` entries and blank `msgstr`
  - all `c-format` strings and `%s/%d/%u` placeholder parity
  - security/auth/policy prompts where mistranslation is high impact.
- Because this is chunk 1/2, final coverage of unresolved strings requires checking chunk 2 before concluding completeness metrics.
