## CHUNK Notes — `sources/virtualization-containers/libvirt/po/fr.po` (bytes `0-262144`)

### Purpose
French gettext catalog for libvirt UI/CLI/daemon messages. This chunk contains:
- PO header metadata (project/versioning/translation workflow).
- Large sets of `msgid`/`msgstr` pairs for help text, errors, diagnostics, and operational messages across libvirt components.

### Important symbols / configuration
- Header fields:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2025-02-19`
  - `Language: fr`
  - `Plural-Forms: nplurals=2; plural=n > 1;`
  - `X-Generator: Weblate 5.10`
- Formatting markers that must stay structurally exact:
  - C-format placeholders: `%1$s`, `%2$d`, `%1$llu`, etc.
  - Newline/layout-sensitive help blocks.
  - Flags like `#, c-format`, `#, sh-format`, and occasional `#, fuzzy`.
- Empty translations (`msgstr ""`) indicate untranslated entries in this chunk.

### Dependencies
- GNU gettext toolchain (`msgfmt`, runtime `libintl` behavior).
- libvirt source message extraction (`.pot` updates) and translation platform workflow (Weblate/Fedora translation infra).
- Runtime consumers: `virsh`, daemon/admin tools (`libvirtd`, `virtlogd`, `virtlockd`), and subsystem-specific drivers.

### Integration role
- Acts as localization data loaded at runtime for French locale.
- Touches many functional surfaces: migration, storage, networking, CPU/NUMA, security, snapshots/checkpoints, auth/TLS, device hotplug, etc.
- Maintains operator-facing consistency across CLI usage text and error handling.

### Risks observed in this chunk
- Placeholder fidelity risk: any mismatch in positional specifiers can break formatting/runtime output.
- Incomplete localization: multiple `msgstr ""` entries remain untranslated.
- Quality inconsistency: mixed terminology/style and occasional awkward/incorrect French phrasing.
- Potential drift: header shows newer POT date than revision date, so newer strings may lag.
- `fuzzy` entries may ship with low-confidence translations if not reviewed.

### Study notes
- Prioritize QA on `c-format` entries first (placeholder count/order/type).
- Run translation validation (`msgfmt --check-format`) before packaging.
- Audit untranslated/fuzzy entries and high-impact operator paths (auth failures, migration/storage errors, CLI usage).
- Keep glossary/style consistent for repeated technical terms (domain, pool, snapshot, checkpoint, bridge, etc.).
- This is only chunk `1/6`; final assessment should reconcile consistency across remaining chunks.
