### `sources/virtualization-containers/libvirt/po/id.po` (chunk `00004/00004`)

- **Purpose**
  - Indonesian (`id`) gettext catalog for libvirt user-facing strings (errors, CLI help text, capability/validation messages).
  - This chunk is the tail segment, dominated by `unknown*`, `unsupported*`, `vcpu*`, `virtio*`, storage/network/device validation, and command-help phrasing.

- **Important symbols / configuration patterns**
  - `msgid` = source English string, `msgstr` = Indonesian translation.
  - Format-sensitive entries are marked `#, c-format` and use positional specifiers like `%1$s`, `%2$d`, `%1$zu`.
  - `#, fuzzy` marks uncertain/stale translations needing review.
  - Many entries have empty `msgstr ""` (currently untranslated).
  - `#~ msgid/#~ msgstr` are obsolete/deprecated strings retained for translation history.

- **Dependencies**
  - GNU gettext pipeline (`.po` processing into runtime message catalogs).
  - libvirt code paths that emit these exact `msgid` values (virsh, drivers, parser/validator, runtime error reporting).
  - Strict C printf compatibility for placeholder types/order.

- **Integration role**
  - Provides localization for operational diagnostics across virtualization subsystems (QEMU/Xen/VZ, storage pools/volumes, networking, migration, vCPU hotplug, virtio devices).
  - Affects administrator UX directly when commands fail or validation rejects domain/network XML.

- **Risks**
  - Placeholder mismatch risk in translated `c-format` strings can cause runtime formatting errors or incorrect output.
  - Empty `msgstr` entries cause fallback to English, producing mixed-language UX.
  - `fuzzy` translations may be semantically outdated versus current libvirt behavior.
  - High density of low-level technical terms increases mistranslation risk (e.g., `vhostuser`, `virtio`, hotplug/hotunplug semantics).

- **Study notes**
  - Prioritize QA on `c-format` entries with multiple positional args and integer length modifiers (`%zu`, `%llu`, `%o`).
  - Review consistency of repeated prefixes (`unknown`, `unsupported`, `use of ... requires ...`) to keep terminology uniform.
  - Treat `#~` entries as historical context only; active localization work should focus on non-obsolete, non-fuzzy, empty-target entries first.
