## `sources/base-system/networkmanager/po/tr.po` (Chunk `00001/00002`)

**Purpose**
- Turkish `gettext` catalog for NetworkManager user-facing text.
- Localizes policy prompts, CLI/TUI labels, runtime errors, validation messages, and long setting help text.

**Important symbols / configuration**
- PO header defines locale behavior and catalog provenance:
  - `Language: tr`
  - `Plural-Forms: nplurals=1; plural=0;` (critical Turkish plural rule)
  - `POT-Creation-Date: 2025-12-19`, `PO-Revision-Date: 2025-12-22`
- Standard PO primitives heavily used:
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation (example: `"connection id fallback"`, `"long device name"`)
  - `#, c-format` (format placeholders must stay compatible)
  - `#, fuzzy` (needs translator review)
- Source references (`#:`) map strings to many modules (`src/core/*`, `src/libnm-core-impl/*`, `src/nmcli/*`, `src/nmtui/*`, policy files).

**Dependencies**
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and PO consumers in NetworkManager.
- Tight coupling to message keys emitted from core daemon, libnm, nmcli, nmtui, VPN/plugin subsystems.
- Polkit policy message localization (`org.freedesktop.NetworkManager.policy.in`) included.

**Integration role**
- Central Turkish localization layer across:
  - Privileged action prompts (enable/disable networking, reload, DNS/hostname changes, checkpoints).
  - Device/connection type naming (Wi‑Fi, VLAN, VXLAN, WireGuard, OVS, etc.).
  - Validation and parser diagnostics (IP/DNS/UUID/routing/crypto/keyfile errors).
  - Interactive prompt strings in nmcli/nmtui and secret-agent flows.

**Risks observed in this chunk**
- Multiple `fuzzy` entries and some untranslated/empty-looking newer strings indicate possible stale translations.
- Terminology/typo inconsistencies (e.g., occasional spelling errors, mixed wording) can reduce UX clarity.
- Placeholder-safety risk in `c-format` strings if `%s/%u/%d` ordering or count diverges.
- Semantic drift risk for security/networking terms (WPA/EAP/DNS-over-TLS/MPTCP/OVS) due rapid upstream changes.
- Chunk ends mid-entry, so completeness cannot be concluded from this partial view.

**Study notes**
- Run catalog QA: `msgfmt --check --check-format tr.po`.
- Review and resolve `fuzzy` markers first, then consistency-pass for networking terms.
- Prioritize high-impact strings: polkit actions, auth/secret prompts, and validation errors used in troubleshooting.
- In chunk `00002/00002`, verify untranslated tails and finalize long `settings-docs.h.in` help-text coverage.
