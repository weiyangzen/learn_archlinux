## `sources/virtualization-containers/libvirt/po/hu.po` (chunk `00003-of-00004`)

- **Purpose**
  - Hungarian gettext catalog entries for libvirt/virsh messages.
  - This chunk is dominated by operational/error text for migration, storage, network, snapshot, QEMU agent/monitor, and domain lifecycle paths.

- **Important symbols/configuration**
  - `msgid` = source English string key.
  - `msgstr` = Hungarian translation; many entries here are still empty (`msgstr ""`).
  - `#, c-format` marks format-checked strings with positional placeholders like `%1$s`, `%2$d`, `%1$llu`.
  - `#, fuzzy` marks uncertain/outdated translations needing review.
  - Multi-line quoted strings are used heavily for long diagnostics and CLI help text.

- **Dependencies**
  - GNU gettext toolchain/runtime behavior (PO parsing, locale lookup, fallback).
  - Libvirt subsystems emitting these messages (QEMU driver, migration, storage backends, network, virsh command layer).
  - Translation maintenance flow (`xgettext`/`msgmerge`-style updates implied by PO structure and fuzzy markers).

- **Integration role**
  - Supplies localized CLI output and daemon/user-facing diagnostics when `hu` locale is active.
  - Empty translations fall back to source English, so this file directly impacts Hungarian operator UX quality.
  - Includes both end-user command descriptions and low-level failure messages, so consistency matters across help and troubleshooting output.

- **Risks**
  - High untranslated density in this chunk means mixed-language output in Hungarian environments.
  - `c-format` placeholder mistakes (order/type/count) can break formatting or produce incorrect runtime text.
  - Fuzzy entries may be semantically stale versus current source behavior.
  - Large, nuanced technical strings (migration/snapshot/storage) are prone to terminology drift and ambiguity if translated inconsistently.

- **Study notes**
  - Prioritize review of `c-format` + `fuzzy` + empty `msgstr` entries first (highest correctness impact).
  - Keep positional parameters unchanged when translating (`%1$s`, `%2$d`, etc.).
  - Standardize key terms across this chunk (domain, snapshot, migration, storage pool/volume, hostdev, iothread, vcpu).
  - Validate with gettext checks (`msgfmt -c`) during translation updates to catch format issues early.
