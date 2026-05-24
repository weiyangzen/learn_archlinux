## `sources/desktop/gnome-control-center/po/be.po` (CHUNK `0-262144` of `2`)

### Purpose
- Belarusian (`be`) gettext catalog for GNOME Control Center UI text.
- Maps English source strings (`msgid`) to Belarusian translations (`msgstr`) across many panels (Apps, Network, Privacy, Power, Printers, etc.).
- Also carries translator metadata and pluralization rules used at runtime.

### Important symbols / configuration
- Header metadata:
  - `Project-Id-Version: gnome-control-center main`
  - `POT-Creation-Date: 2026-05-11`
  - `PO-Revision-Date: 2026-05-14`
  - `Language: be`
  - `Plural-Forms: nplurals=3; ...`
- Localization mechanics present:
  - `msgctxt` for disambiguation (same English text, different meaning).
  - `msgid_plural` with indexed `msgstr[0..2]` (Belarusian 3-form plural system).
  - `#, c-format` entries with `%s`, `%d`, `%u`, `%1$s` style placeholders.
- Source linkage:
  - `#:` comments point to `.blp`, `.ui`, `.c`, `.xml.in`, `.desktop.in` origin files, enabling traceability from UI/code to translations.
- Quality signal found:
  - At least one `#, fuzzy` block around “DNS Search Domains” indicates potentially unreviewed translation.

### Dependencies
- GNU gettext toolchain (`msgfmt`, `xgettext`, merge/update workflow).
- GNOME runtime i18n loading of `.mo` compiled output.
- Upstream source string stability in referenced GNOME Control Center modules.

### Integration role
- Central Belarusian language layer for Settings app UX.
- Spans both panel labels and operational/error states (network failures, firmware/security checks, device status, dialogs, confirmations).
- Includes localized search keywords for `.desktop` entries, affecting discoverability in shell search.

### Risks
- `fuzzy` entries can ship stale/incorrect text if not reviewed.
- Placeholder mismatch risk in formatted strings (`%`/positional args) can cause runtime format errors or broken text.
- Terminology consistency risk across high-volume domains (network/security/privacy); inconsistent wording can confuse users.
- Mnemonic/accelerator markers (`_`) can conflict or be lost, reducing keyboard accessibility.
- Security-sensitive messaging (privacy/device security) depends on precise translation; ambiguity can mislead user decisions.

### Study notes
- In chunk 2, verify continuation of header consistency and unresolved fuzzy/untranslated items.
- Run placeholder and plural validation (`msgfmt --check`) and accelerator conflict checks.
- Spot-check high-risk panels first: Privacy/Security, Network auth/VPN, Firmware security, and destructive actions (“Remove”, “Delete”, “Forget”).
