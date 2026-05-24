## `sources/base-system/networkmanager/po/nl.po` (chunk `00001/00002`)  

### Purpose
Dutch (`nl`) gettext catalog for NetworkManager. It maps English `msgid` strings to Dutch `msgstr` for daemon logs, nmcli/nmtui UI text, policy prompts, validation errors, and generated setting documentation.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2022-03-27`
  - `Language: nl`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Standard gettext constructs present:
  - `msgid` / `msgstr`
  - `msgctxt` (context-specific translation keys)
  - `#, c-format` (printf-style placeholder safety)
  - `#, fuzzy` (needs translator review)
- Source references (`#:`) span many subsystems (`src/core`, `libnm-core`, `libnmc-*`, `nmcli`, `nmtui`, crypto, VPN, OVS, WireGuard, IP config, etc.).

### Dependencies
- GNU gettext toolchain and PO workflow (`xgettext/msgmerge/msgfmt` style ecosystem).
- NetworkManager build/runtime localization loading for locale `nl`.
- Upstream source string stability: line references and keys come from generated POT extraction.

### Integration role
- Provides localized UX and diagnostics across:
  - Privilege/policy actions (polkit-facing text),
  - Connection/device state and failure reasons,
  - Validation and parser errors for network settings,
  - Interactive nmcli/nmtui prompts and help text,
  - Generated property docs (`settings-docs.h.in` entries).
- This file is purely data-driven localization; no runtime control flow logic.

### Risks observed in this chunk
- Many `#, fuzzy` entries and many empty `msgstr ""` entries indicate partial/stale translation coverage.
- Terminology consistency risk (e.g., `Wi-Fi` vs `WiFi`, OVS naming variants, interface/type naming style).
- Placeholder correctness risk in `c-format` entries if formatting tokens drift from source.
- Security/diagnostic clarity risk: untranslated or fuzzy strings in auth/crypto/VPN error paths reduce operator usability.
- Chunk is truncated mid-entry (ends inside `settings-docs.h.in` content), so full-file completeness cannot be judged yet.

### Study notes
- Treat as localization quality surface, not behavior source.
- Prioritize review of:
  - `fuzzy` items,
  - empty translations in policy/security/error messages,
  - long generated docs where English fallback may dominate.
- For future diff review, focus on header date drift and newly added msgids from modern features (WireGuard, SR-IOV, OVS, MPTCP, DNS-over-TLS, etc.) to detect untranslated additions quickly.
