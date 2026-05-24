## Chunk Notes: `sources/virtualization-containers/libvirt/po/sv.po` (bytes 0–262144 of 6 chunks)

### Purpose
- Swedish (`sv`) gettext catalog for libvirt user-facing text.
- Maps English `msgid` strings to Swedish `msgstr` for CLI help, runtime errors, status messages, and operational logs.
- This chunk includes file header metadata plus a large early slice of messages (roughly help text through many `Failed to ...` errors).

### Important Symbols / Configuration
- Standard PO header fields are present:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2026-01-19`
  - `Language: sv`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Weblate 5.15.2`
- Many entries are marked `#, c-format`, meaning placeholder order/types must be preserved (`%1$s`, `%2$d`, `%1$llu`, etc.).
- Contains command help blocks for tools/daemons (e.g., options like `--connect`, `--readonly`, `--daemon`, `--pid-file`) and subsystem-specific paths (`virtlockd`, `virtlogd`).

### Dependencies
- GNU gettext localization flow (`.pot` template -> `.po` language catalogs -> compiled `.mo`).
- Upstream libvirt source strings from C code and CLI components (virsh/daemon/admin tooling).
- Translation platform workflow (header indicates Weblate/Fedora translation pipeline).

### Integration Role
- Provides Swedish localization for broad libvirt surfaces:
  - CLI usage/help text
  - Authorization/access-control prompts
  - Hypervisor/storage/network/migration/checkpoint/snapshot/device lifecycle diagnostics
- Runtime behavior is driven by locale selection; this file does not change logic, only rendered text.

### Risks / Quality Concerns
- Placeholder-safety risk: any mismatch in `c-format` placeholders can break output or cause runtime formatting issues.
- Terminology consistency risk across a very large catalog (same technical term translated in multiple ways).
- Mixed punctuation/Unicode style (quotes, ellipsis, long dashes) may cause inconsistent UX.
- Chunk is truncated mid-entry (`"Failed to probe capabilities for %1..."`), so full-message integrity must be validated across chunk boundaries.

### Study Notes
- This is high-coverage localization content, not feature logic.
- For deeper review, prioritize:
  - `c-format` placeholder parity checks
  - consistency of security/auth and migration terminology
  - fuzzy/untranslated/stale entry detection in later chunks
- Since this is only chunk 1/6, final quality conclusions should wait until all chunks are inspected.
