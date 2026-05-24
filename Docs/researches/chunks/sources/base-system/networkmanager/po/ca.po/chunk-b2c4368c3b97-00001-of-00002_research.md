## `sources/base-system/networkmanager/po/ca.po` (CHUNK `chunk-b2c4368c3b97-00001-of-00002`)

### Purpose
Catalan (`ca`) gettext catalog for NetworkManager UI/CLI/runtime strings. It localizes:
- Polkit action labels/descriptions
- Core daemon and config errors
- `libnm` validation errors
- `nmcli`/`nmtui` prompts and status text
- Generated settings documentation help text

### Important Symbols / Configuration
- PO header metadata:
  - `Language: ca`, `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date: 2023-06-16`
  - `PO-Revision-Date: 2025-09-28`
- Translation control markers:
  - `#, fuzzy` indicates uncertain/outdated translations needing review.
  - `#, c-format` marks format-string-sensitive entries (`%s`, `%d`, etc.).
  - `msgctxt` used for context-disambiguated strings (e.g., connection fallback name).
- Source mapping via `#:` spans many modules (`src/core`, `libnm-core`, `libnmc`, `nmcli`, `nmtui`, policy files).

### Dependencies
- GNU gettext toolchain (`msgfmt`, merge/update flow from POT templates).
- NetworkManager source strings across many components; this PO is tightly coupled to upstream `msgid` changes.
- Build/install localization pipeline (compiled `.mo` consumption at runtime).

### Integration Role
Acts as the Catalan localization layer for most user-facing diagnostics and prompts. Because it includes strings from policy, daemon, libraries, and CLIs, its quality directly affects:
- Admin troubleshooting (`nmcli`/logs)
- Security/policy comprehension (polkit prompts)
- Setup/edit UX (`nmtui`/interactive fields)

### Risks Observed in This Chunk
- High count of `fuzzy` entries suggests incomplete refresh after upstream string changes.
- Some `msgstr` are empty (untranslated), which will fall back to English.
- Potential semantic drift/terminology mismatch in changed terms (e.g., PAN/NAP-related strings).
- Format-string safety risk in `c-format` entries if placeholders diverge.
- Possible translation correctness issues in technical terms (protocol names, IPv4/IPv6 wording) that could mislead users.

### Study Notes
- Prioritize review of all `fuzzy` + empty `msgstr` entries.
- Run `msgfmt --check` to catch placeholder/type mismatches.
- Diff against current POT to identify newly changed upstream strings.
- Create/align a Catalan networking glossary (VPN, tunnel, key management, policy wording) for consistency across `nmcli`, `nmtui`, and daemon errors.
