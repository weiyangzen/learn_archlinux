### `sources/base-system/networkmanager/po/mk.po` (chunk `00001/00002`)

**Purpose**
- Macedonian (`mk`) gettext catalog for NetworkManager UI/CLI/errors/help text.
- Maps `msgid` (English source strings) to `msgstr` (Macedonian translations) across core daemon, `libnm*`, `nmcli`, `nmtui`, policykit prompts, and settings documentation text.

**Important symbols/configuration in this chunk**
- PO header metadata:
  - `Project-Id-Version: NetworkManager`
  - `POT-Creation-Date: 2022-08-15`
  - `PO-Revision-Date: 2016-04-16`
  - `Language: mk`
  - `Plural-Forms: nplurals=3; plural= n==1 || n%10==1 ? 0 : 1`
  - `X-Generator: Zanata 3.9.6`
- Localization mechanics present:
  - `msgctxt` (e.g., `"connection id fallback"`, `"long device name"`) for disambiguation.
  - `#, c-format` markers indicating runtime format placeholders must be preserved.
  - `#, fuzzy` appears on some entries, indicating uncertain/outdated translation state.
- Content coverage in this chunk includes:
  - Policy authorization messages (`org.freedesktop.NetworkManager.policy`).
  - Connection/device type labels (Ethernet, Wi‑Fi, VLAN, WireGuard, etc.).
  - Validation and error strings from many subsystems (IP config, VPN, crypto, OVS, team, bridge, tunnel).
  - Very long user-facing setting docs from `settings-docs.h.in`.

**Dependencies**
- Depends on gettext toolchain and runtime locale loading.
- Tied to many source files via `#:` references (core C files, nmcli/nmtui/libnm modules).
- Formatting correctness depends on placeholder compatibility with C `printf`-style call sites.

**Integration role**
- Central localization artifact used when `LANG=mk*`; affects daemon errors, CLI output, TUI prompts, and help/docs text consistently across modules.
- Acts as a cross-cutting UX layer rather than business logic.

**Risks observed in this chunk**
- Many `msgstr ""` entries are untranslated, so Macedonian users will see English fallback broadly.
- Old `PO-Revision-Date` vs newer POT date suggests possible drift from current source strings.
- `fuzzy` entries can produce inaccurate wording if not reviewed.
- High risk of runtime format issues if `%s/%d/%u` placeholders are mistranslated in later edits.
- Chunk ends mid-file (truncated), so completeness/consistency cannot be assessed yet.

**Study notes**
- In chunk `00002/00002`, verify:
  - Remaining entries and whether plural forms (`msgid_plural`) appear.
  - Placeholder parity checks (`msgid` vs `msgstr`) for `c-format` lines.
  - Count and prioritize untranslated/fuzzy high-visibility strings (nmcli errors, policy prompts, secrets/auth dialogs).
