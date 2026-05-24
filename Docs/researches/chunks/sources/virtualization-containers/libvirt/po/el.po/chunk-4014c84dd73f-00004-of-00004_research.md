## CHUNK Notes: [sources/virtualization-containers/libvirt/po/el.po](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/po/el.po)

### Purpose
This chunk is the tail of the Greek gettext catalog for libvirt/virsh messages (roughly `s`→`z` keys). It localizes CLI/help text and runtime errors, especially around QEMU capabilities, device models, migration, storage, snapshots, and validation failures.

### Important symbols / configuration patterns
- `msgid` / `msgstr`: source string to translated Greek output mapping.
- `#, c-format`: format-checked strings with positional specifiers (`%1$s`, `%2$d`, etc.); translator must preserve placeholders.
- `#, fuzzy`: tentative/outdated translations needing review.
- `#~ msgid` / `#~ msgstr`: obsolete/removed historical entries retained by gettext tools.
- Many entries have empty `msgstr ""`, indicating untranslated strings.

### Dependencies
- GNU gettext PO workflow (`xgettext/msgmerge/msgfmt`) and runtime locale loading.
- Libvirt code paths that emit these exact `msgid` keys (QEMU, storage, network, virsh command layer).
- Format-string safety depends on gettext validation (`msgfmt --check-format` behavior in build/CI).

### Integration role
- User-facing localization layer for libvirt daemons/tools; does not change logic, but controls operator-facing diagnostics and command descriptions.
- Strongly tied to fast-moving feature checks (e.g., SGX, virtiofs, vDPA, swtpm, migration flags), so PO drift reflects feature churn.

### Risks
- Empty translations cause mixed-language UX (English fallback among Greek messages).
- `fuzzy` entries may be semantically stale after upstream msgid changes.
- Placeholder/order mistakes in `c-format` strings can produce broken output or runtime formatting issues.
- Obsolete `#~` entries can add noise during maintenance if not periodically pruned.

### Study notes
- This segment is heavily validation/error-centric (`unsupported`, `unexpected`, `unknown`, `unable to...`), useful for mapping libvirt’s failure taxonomy.
- Good follow-up checks for this file:
  1. Count untranslated/fuzzy entries.
  2. Run format-string validation for positional specifiers.
  3. Prioritize high-frequency operational paths (migration, storage, network, snapshot, QEMU capability errors) for translation completeness.
