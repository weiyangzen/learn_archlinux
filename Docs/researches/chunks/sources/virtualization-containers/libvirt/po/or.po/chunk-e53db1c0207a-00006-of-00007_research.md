### `sources/virtualization-containers/libvirt/po/or.po` (chunk `chunk-e53db1c0207a-00006-of-00007`)

**Purpose**
- This chunk is part of libvirt’s Odia (`or`) gettext catalog, mapping English runtime/CLI strings (`msgid`) to localized text (`msgstr`).
- It covers a dense set of operational/error messages across VM lifecycle, storage, snapshots, networking, migration, security labeling, and QEMU capability checks.

**Important symbols / format mechanics**
- `msgid` / `msgstr`: source string and translation.
- `#, c-format`: string contains `printf`-style placeholders; translators must preserve type/order.
- Positional placeholders are heavily used (`%1$s`, `%2$d`, `%1$llu`, etc.), which is critical for reordered grammar in localization.
- `#, fuzzy`: translation marked uncertain/outdated; needs review.
- Empty `msgstr ""`: untranslated entries.
- `#~`: obsolete/removed historical messages retained for translator context.
- Multi-line `msgid` blocks are common for long diagnostics/help text.

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and libvirt’s i18n build flow.
- Runtime locale resolution in libvirt/virsh that loads compiled `.mo` from this `.po`.
- Validation behavior depends on format-checking in `msgfmt` for `c-format` entries.

**Integration role**
- Directly affects user-facing diagnostics/help in virsh/libvirtd when locale is Odia.
- High-impact areas in this chunk include:
  - capability gating (“not supported with this QEMU binary”),
  - migration constraints/timeouts,
  - storage/snapshot safety checks,
  - CPU/vCPU topology/hotplug validation,
  - security context/SELinux/AppArmor failures.

**Risks**
- `fuzzy` + empty translations can cause mixed-language UX and unclear operator guidance.
- Any placeholder mismatch in `c-format` strings can cause runtime formatting errors or incorrect variable display.
- Subtle semantic drift in safety-critical messages (migration/snapshot/security) can mislead incident response.
- Obsolete `#~` entries may confuse maintainers if mistakenly revived instead of updating active keys.

**Study notes**
- Prioritize auditing all `#, fuzzy` and empty `msgstr` lines in this range.
- Run strict format validation (`msgfmt --check-format`) focused on positional specifiers.
- Compare repeated “unsupported/unknown/unexpected” families for consistency of terminology in Odia.
- Treat migration, snapshot, and security-label strings as highest review priority due to operational risk.
