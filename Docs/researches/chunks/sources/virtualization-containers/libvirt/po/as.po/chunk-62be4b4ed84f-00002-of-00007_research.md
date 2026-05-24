### `sources/virtualization-containers/libvirt/po/as.po` (chunk `00002/00007`)
- **Purpose**
  - Assamese (`as`) gettext catalog segment for libvirt/virsh messages.
  - Covers a large block of runtime errors, validation failures, command help text, and authorization strings (not code logic).

- **Important symbols/configuration**
  - `msgid` = source English string, `msgstr` = Assamese translation.
  - Flags seen:
    - `#, c-format` and `#, sh-format`: translated string must preserve printf/shell placeholders.
    - `#, fuzzy`: translation is tentative/outdated and needs review.
  - Placeholders heavily used: `%1$s`, `%1$d`, `%1$zu`, `%1$llu`, `$uri`, etc.; order/index is significant.
  - Some entries have empty `msgstr` (untranslated in this segment).

- **Dependencies**
  - GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and libvirt i18n loading at runtime.
  - Tight coupling to upstream msgids from libvirt C code and virsh CLI text.

- **Integration role**
  - Directly affects user-visible diagnostics/help in Assamese for domain/network/storage/node-device/migration/security workflows.
  - Includes modern feature surface strings (IOMMU, TDX, NVMe, network ports, authz), indicating this PO file tracks broad libvirt subsystem coverage.

- **Risks**
  - `fuzzy` or stale translations can mislead operations/debugging.
  - Placeholder mismatch is high-risk (runtime format errors or wrong values shown).
  - Empty translations fall back to English, causing mixed-language UX.
  - Minor corruption signs in this chunk view (e.g., leading replacement char `�`, some awkward/duplicated Assamese phrases) should be validated against full file encoding/content.

- **Study notes**
  - Prioritize QA on:
    - all `fuzzy` entries,
    - all `c-format`/`sh-format` placeholder integrity,
    - empty `msgstr` lines.
  - Run format validation (`msgfmt --check-format`) and translation lint before release.
  - Focus review on high-frequency failure paths (“Failed to…”, “Invalid…”, “Missing…”, auth/permission messages) since operator impact is highest.
