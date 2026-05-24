## `sources/base-system/networkmanager/po/bg.po` (chunk 1/2)

**Purpose**
- Bulgarian (`bg`) GNU gettext catalog for NetworkManager UI/CLI/log/policy text.
- Maps English `msgid` strings to Bulgarian `msgstr` across core daemon, libnm, nmcli, nmtui, crypto, VPN/plugin, and policykit prompts.

**Important symbols and configuration**
- PO header metadata is present and important for tooling/runtime:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2026-01-22`
  - `PO-Revision-Date: 2025-12-28`
  - `Language: bg`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Translation mechanics seen in this chunk:
  - `msgid` / `msgstr` pairs
  - `msgctxt` (context-specific strings, e.g. connection-id fallback)
  - `#, c-format` (format placeholders must be preserved)
  - `#, fuzzy` (needs review)
- Source references (`#:`) tie each string to exact C/source locations, enabling traceability.

**Dependencies**
- GNU gettext workflow (`xgettext/msgmerge/msgfmt`) and NetworkManager build localization pipeline.
- Runtime consumers include NetworkManager daemon, `libnm*`, `nmcli`, `nmtui`, and polkit-facing messages.
- Correctness depends on stable placeholder parity (`%s`, `%u`, `%d`, etc.) and UTF-8 validity.

**Integration role**
- Provides end-user Bulgarian text for:
  - authorization/policy actions,
  - connection type labels,
  - validation/error reporting,
  - secret prompts and VPN/authentication flows.
- Broadly affects UX and operator diagnosability in CLI/TUI and service logs/errors.

**Risks observed in this chunk**
- Several untranslated entries (`msgstr ""`) remain.
- Many `fuzzy` entries indicate potentially outdated or low-confidence translations.
- Semantics drift risk in sensitive errors/policy prompts (misleading troubleshooting guidance).
- Format-string risk if placeholder/order diverges in translated `c-format` messages.
- Large cross-module surface means inconsistent terminology (e.g., connection/port/controller terms) can confuse users.

**Study notes**
- Prioritize QA on:
  - all `fuzzy` and empty `msgstr` entries,
  - `c-format` entries with multiple placeholders,
  - security/auth/polkit/VPN and networking validation messages.
- Validate with `msgfmt --check --check-format`.
- Because this is chunk 1/2, finalize conclusions only after checking remaining file portion for additional untranslated/fuzzy clusters and consistency patterns.
