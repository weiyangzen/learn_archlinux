### `sources/virtualization-containers/libvirt/po/as.po` (chunk `00006/00007`)
**Purpose**
- Assamese (`as`) gettext catalog for libvirt/virsh/libvirtd user-facing text.
- This chunk is heavily error/validation/help messaging around virtualization features (QEMU, storage, migration, vCPU, snapshots, network, security labels, etc.).

**Important symbols/configuration**
- `msgid` = source English string key; `msgstr` = Assamese translation.
- `#, c-format` marks format-string entries that must preserve placeholders like `%1$s`, `%2$d`, `%1$llu`.
- `#, fuzzy` marks uncertain/needs-review translations.
- `#~` marks obsolete/deprecated entries kept for translator history.
- Empty `msgstr ""` indicates untranslated strings.

**Dependencies**
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and libvirt i18n build pipeline.
- Runtime locale resolution (`LANG/LC_MESSAGES`) in libvirt tools/services.
- Tight coupling to upstream source strings: any msgid change invalidates old mappings.

**Integration role**
- Provides localized UX for:
  - CLI commands/help text (`start`, `shutdown`, `snapshot`, etc.).
  - Hypervisor capability/unsupported-feature diagnostics.
  - Validation and parser errors (XML, URI, device config, limits).
- Directly affects operator comprehension during troubleshooting and automation logs.

**Risks**
- Placeholder mismatch risk in `c-format` entries can cause runtime formatting errors or broken messages.
- Fuzzy/untranslated strings create mixed-language output and reduced clarity.
- Obsolete `#~` entries can hide translation drift during maintenance.
- Technical nuance loss: many strings express strict constraints (ranges, feature gates, mutual exclusions); mistranslation can cause operator mistakes.
- Partial-chunk limitation: cannot verify catalog headers/plural rules/charset metadata from this slice alone.

**Study notes**
- Prioritize QA on `c-format` + `fuzzy` + empty `msgstr` entries first.
- Compare recurring capability patterns (`"...is not supported with this QEMU binary"`) for consistency.
- Validate numeric/range semantics in translated constraints (`must be`, `out of range`, `%1$d > %2$d`).
- Review old `#~` strings to ensure modern equivalents are correctly translated and not regressed.
