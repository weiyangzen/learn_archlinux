## `sources/virtualization-containers/libvirt/po/cs.po` (chunk `chunk-7f0cebf08fb3-00001-of-00006`)

### Purpose
Czech (`cs`) gettext catalog for libvirt UI/CLI/daemon strings.  
This chunk contains the PO header plus a large early segment of translated messages (help text, errors, status lines, authorization prompts, migration/storage/network/domain operations).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2026-03-26`
  - `Language: cs`
  - `Plural-Forms: nplurals=3; plural=(n==1)?0:(n>=2&&n<=4)?1:2;`
  - `X-Generator: Weblate 5.16.2`
- Formatting-critical entries:
  - Extensive `#, c-format` usage with positional placeholders (`%1$s`, `%2$d`, `%1$llu`, etc.).
  - Command/help blocks preserve option syntax and whitespace/newlines.
- Observed untranslated entries in this chunk (`msgstr ""`) indicate incomplete localization for some strings.

### Dependencies
- GNU gettext PO/MO toolchain (compile/load translations).
- Libvirt’s i18n extraction pipeline (`msgid` source strings from many C modules/tools).
- Runtime locale selection in libvirt/virsh/daemons.
- Translation workflow tooling (Weblate/Fedora infrastructure, per header links).

### Integration role
Acts as the Czech language layer for user-facing text across:
- `virsh`/admin shell usage/help output.
- Daemon/service diagnostics (`virtlogd`, `virtlockd`, auth/TLS/policy errors).
- Hypervisor/storage/network/domain lifecycle and validation error reporting.

### Risks
- Placeholder mismatch risk in `c-format` strings can cause runtime formatting errors or broken messages.
- Mixed translated/untranslated messages degrade UX consistency.
- Terminology/style inconsistency across a very large catalog (already visible in phrasing variation).
- This chunk ends mid-entry (`"Failed to ..."`), so integrity must be checked on full file (not just this partial view).

### Study notes
- Prioritize automated checks: `msgfmt --check-format` and untranslated/fuzzy entry scans.
- Audit high-impact strings first: auth/security/migration/storage errors and CLI help blocks.
- Validate placeholder order/count strictly, especially positional formats.
- Compare repeated command-option paragraphs for consistency (some near-duplicates appear for different daemons).
