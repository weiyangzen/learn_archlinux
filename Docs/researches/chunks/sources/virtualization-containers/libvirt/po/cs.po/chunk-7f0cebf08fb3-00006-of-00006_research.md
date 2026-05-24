### `sources/virtualization-containers/libvirt/po/cs.po` (chunk `00006/00006`)

- **Purpose**
  - Czech localization catalog for libvirt/virsh messages.
  - This tail chunk covers many runtime validation/error strings (mostly `v*` to `z*`) plus a large block of obsolete historical entries.

- **Important symbols / configuration**
  - `msgid` = canonical English source string; `msgstr` = Czech translation.
  - `#, c-format` marks printf-style format strings; positional placeholders are heavily used (for example `%1$s`, `%2$zu`, `%1$x`) and must stay structurally compatible.
  - `#~ msgid` / `#~ msgstr` are obsolete entries retained by gettext tooling history.
  - `#, fuzzy` appears on some obsolete items, indicating uncertain/outdated translation quality.
  - Multi-line quoted strings and escaped quotes are common; exact punctuation/placeholder order matters.

- **Dependencies**
  - GNU gettext PO workflow (`xgettext/msgmerge/msgfmt` style ecosystem).
  - Upstream libvirt message keys from drivers, XML parsers, QEMU capability checks, virsh command help/output.

- **Integration role**
  - Supplies localized text for CLI/UI-visible diagnostics and help without changing behavior.
  - Acts as a translation mirror of evolving libvirt features (virtio/vhost/vfio/vNUMA/VNC/watchdog/network/storage, etc.).

- **Risks**
  - Placeholder mismatches in `c-format` strings can break formatting or produce wrong diagnostics.
  - Obsolete (`#~`) and fuzzy content can mislead reviewers if mistaken for active messages.
  - Terminology drift/inconsistency across old vs active entries (same feature translated differently over time).

- **Study notes**
  - For behavior/source tracing, search by `msgid` in code; PO content itself is data, not logic.
  - Treat `#~` blocks as historical context (useful for feature evolution), not active runtime translations.
  - This chunk is especially useful for mapping libvirt’s compatibility/unsupported-path error surface in Czech.
