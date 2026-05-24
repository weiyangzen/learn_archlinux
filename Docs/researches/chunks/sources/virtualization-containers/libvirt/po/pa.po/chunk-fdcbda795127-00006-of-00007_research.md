## `sources/virtualization-containers/libvirt/po/pa.po` (chunk `chunk-fdcbda795127-00006-of-00007`)

**Purpose**
- Punjabi (`pa`) gettext catalog content for libvirt/virsh user-facing text.
- This chunk is heavily focused on diagnostics and CLI/help strings in the `t`→`z` lexical range.

**Important symbols/configuration**
- `msgid` = source English string; `msgstr` = Punjabi translation.
- Flags seen:
  - `#, fuzzy`: translation needs review (possibly outdated/inexact).
  - `#, c-format`: contains format placeholders like `%1$s`, `%2$d`; placeholder integrity is critical.
  - `#~`: obsolete/removed historical entries kept for translator context.
- Multiple entries have empty `msgstr ""` (untranslated), especially newer feature/error paths.

**Dependencies**
- GNU gettext PO workflow (`xgettext`/`msgmerge`/`msgfmt`) and locale loading at runtime.
- Source strings originate from libvirt drivers/commands (QEMU, Xen, storage/network/security code paths), visible via terms like `virtiofs`, `vhostuser`, `SEV`, migration, vCPU hotplug, SELinux/AppArmor.

**Integration role**
- Feeds localized output for libvirt daemon and `virsh` command UX: errors, warnings, option help, validation failures.
- Reflects capability-gated virtualization behavior (many “unsupported/unknown/unexpected/unable” strings), so translation coverage directly affects operability/debugging for Punjabi users.

**Risks**
- Fuzzy/empty translations can produce mixed-language output and reduce diagnostic clarity.
- `c-format` placeholder mismatch risk (ordering/type) can break runtime formatting quality or cause message-format issues.
- Large number of capability/error strings suggests frequent upstream churn; translation drift is likely.
- Initial chunk begins mid-text (boundary artifact), so local continuity checks should use full file context.

**Study notes**
- Prioritize review of:
  - `fuzzy` + `c-format` entries first.
  - empty `msgstr` for high-frequency runtime errors.
  - terminology consistency across `unknown` vs `unsupported` vs `unexpected` vs `unable`.
- The `#~` block is non-runtime but useful to track removed/renamed message evolution.
