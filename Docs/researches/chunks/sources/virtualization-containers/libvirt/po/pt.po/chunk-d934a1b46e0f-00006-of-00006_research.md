### `sources/virtualization-containers/libvirt/po/pt.po` (chunk `...00006-of-00006`)

- **Purpose**
  - Portuguese (`pt`) gettext catalog entries for libvirt/virsh UI and error messages.
  - This tail chunk is dominated by runtime diagnostics, CLI help text, and backend capability/validation errors.

- **Important symbols / localization mechanics**
  - `msgid` / `msgstr`: source English string to translated Portuguese string mapping.
  - `#, c-format`: format-string-sensitive entries with placeholders like `%1$s`, `%1$d`, `%1$llu`; ordering must be preserved.
  - `#~ msgid` / `#~ msgstr`: obsolete/removed historical translations kept as comments.
  - `#, fuzzy`: low-confidence or potentially outdated translations needing review.

- **Key content themes in this chunk**
  - Driver capability constraints (notably `vz`/Virtuozzo: VNC-only graphics, VGA-only adapter, single video adapter).
  - Job/migration flow messaging (`--wait`, mirroring phase, cancel behavior, zero-copy migration).
  - Storage/network/XML validation and parser errors (WWN rules, XPath/XML, protocol/type unknowns, disk/graphics/model enum errors).
  - Large block of legacy fuzzy/obsolete strings for domain lifecycle and device parsing.

- **Dependencies**
  - GNU gettext toolchain and libvirt i18n extraction/update flow.
  - Upstream libvirt C sources that emit these exact `msgid` strings.
  - Runtime consumers: libvirt daemon + virsh CLI (messages surfaced to users/operators).

- **Integration role**
  - User-facing operability layer: translations affect troubleshooting quality for Portuguese users.
  - Acts as a compatibility surface between evolving backend error vocabulary and stable localized UX.

- **Risks observed**
  - High stale-translation risk in `#~` and `fuzzy` blocks; may diverge from current code paths.
  - Format-placeholder integrity risk (`c-format`): any mismatch can break output or crash formatting paths.
  - Terminology inconsistency risk (e.g., mixed wording for network/protocol/device concepts) can confuse ops.

- **Study notes**
  - Prioritize audit of active `c-format` entries in this region for placeholder parity.
  - Treat fuzzy + obsolete blocks as migration debt indicators; verify whether current active equivalents exist.
  - Use this chunk as a map of late-stage error taxonomy (device models, protocol types, migration/storage edge cases) when tracing libvirt validation paths.
