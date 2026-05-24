## `sources/virtualization-containers/libvirt/po/nl.po` (CHUNK `chunk-d9c9534e1a42-00003-of-00005`)

- **Purpose**
  - Dutch (`nl`) gettext catalog for libvirt user-facing strings.
  - This chunk is a mid-file slice (starts/ends mid-entry), dominated by runtime errors, CLI help text, and capability/validation messages.

- **Important symbols/configuration**
  - `msgid` = source English string; `msgstr` = Dutch translation.
  - Flags seen:
    - `#, c-format`: string contains printf-style placeholders; translation must preserve format semantics.
    - `#, fuzzy`: translation is approximate/outdated and needs review.
  - Positional specifiers are common (`%1$s`, `%2$d`, `%1$llu`), indicating strict argument ordering requirements.
  - Many entries have empty `msgstr ""` (untranslated in this snapshot).

- **Dependencies**
  - Gettext PO/MO toolchain (`xgettext`, `msgfmt`, runtime locale loading).
  - libvirt codebase message keys (virsh, drivers, XML parsing, migration, storage/network subsystems).
  - C format-string compatibility requirements between source and translation.

- **Integration role**
  - Supplies localized diagnostics/help for libvirt tooling and APIs, especially:
    - XML/XPath parsing and schema checks
    - snapshot/checkpoint lifecycle
    - disk/block job operations
    - migration flows/options
    - hostdev/network/interface operations
    - auth/security/cgroup/QEMU capability checks
  - Affects operator UX, troubleshooting speed, and CLI clarity for Dutch users.

- **Risks observed in this chunk**
  - High churn indicators: many `fuzzy` and untranslated entries may cause mixed-language output.
  - Format-string risk: any mismatch in `%...` tokens can cause runtime formatting errors or misleading messages.
  - Terminology consistency risk across subsystems (snapshot/checkpoint/migration/device terms).
  - Because chunk boundaries are partial, individual entry completeness cannot be validated here.

- **Study notes**
  - Prioritize QA on `c-format` + `fuzzy` entries first.
  - Track untranslated hot paths (migration, block jobs, hostdev/network) since they are frequent operational surfaces.
  - When reviewing, verify placeholder count/type/order exactly matches `msgid`.
  - Expect this file to mirror upstream feature growth; untranslated strings likely map to newer libvirt functionality.
