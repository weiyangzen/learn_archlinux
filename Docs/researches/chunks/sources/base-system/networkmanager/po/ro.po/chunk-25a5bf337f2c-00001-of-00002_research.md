## `sources/base-system/networkmanager/po/ro.po` (CHUNK 1/2)

### Purpose
Romanian (`ro`) gettext catalog for NetworkManager user-facing text. It localizes messages emitted across daemon/core, `libnm*`, `nmcli`, `nmtui`, policy descriptions, crypto/parsing errors, and setting documentation text.

### Important symbols/configuration
- PO header metadata:
  - `Language: ro`, `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=3; plural=n==1 ? 0 : (n==0 || (n%100 > 0 && n%100 < 20)) ? 1 : 2;`
  - `POT-Creation-Date: 2022-08-15`, `PO-Revision-Date: 2022-03-14`
- Structural markers used heavily:
  - `msgid` / `msgstr`, `msgctxt`, `#, c-format`, `#, fuzzy`, source refs (`#:`).
- Context-sensitive entries exist (for example connection fallback IDs and long device name composition), so `msgctxt` is semantically important.
- Many strings are validation/error text and CLI/docs help text; placeholder fidelity (`%s`, `%u`, `%d`, `%lld`, etc.) is critical.

### Dependencies
- Gettext toolchain and runtime locale loading (`msgfmt`, `bindtextdomain`, locale packs).
- Upstream message extraction from many modules (`src/core/*`, `src/libnm-core-impl/*`, `src/libnmc-setting/*`, `src/nmcli/*`, policy files, generated docs headers).
- Build/runtime integration with NetworkManager i18n catalogs under the `ro` locale.

### Integration role
Acts as a cross-cutting localization layer: the same catalog serves daemon errors, device/connection state reasons, policy prompts, and interactive CLI/TUI prompts. It directly affects Romanian UX and diagnosability for network/security configuration issues.

### Risks observed in this chunk
- Incomplete localization: multiple `msgstr ""` (untranslated) entries for newer/complex features (notably OVS, WireGuard, routing rules, proxy/ethtool validations, long settings docs).
- `#, fuzzy` entries indicate potentially stale translations after source string changes.
- Mixed terminology quality risks (network/security terms may be inconsistent).
- Format-string safety risk if placeholders diverge from `msgid` (needs automated checks).
- Chunk ends mid-entry (`settings-docs.h.in` text), so this is only a partial view.

### Study notes
- Run translation QA: `msgfmt --check --statistics ro.po` to catch format/plural/fuzzy issues.
- Prioritize untranslated/fuzzy strings in high-impact paths:
  - connection activation failures,
  - security/auth prompts,
  - `nmcli` setting help/validation.
- Review consistency of technical terms (e.g., “setting”, “route”, “key management”, “slave/master” terminology).
- Reconcile metadata timeline (`PO-Revision-Date` predates `POT-Creation-Date`) as a signal of pending sync.
