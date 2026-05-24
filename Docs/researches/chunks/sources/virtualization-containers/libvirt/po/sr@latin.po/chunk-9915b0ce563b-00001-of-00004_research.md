## `sources/virtualization-containers/libvirt/po/sr@latin.po` (chunk `00001/00004`)

**Purpose**
- Serbian (Latin) gettext catalog for libvirt UI/CLI/runtime messages.
- Maps English `msgid` strings to localized `msgstr` for tools/daemons like `virsh`, `virtlockd`, `virtlogd`, and driver-specific paths.

**Important symbols/configuration**
- PO header metadata:
  - `Language: sr@latin`
  - `Plural-Forms: nplurals=3; ...` (Serbian plural rules)
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2015-03-03` (notably old vs POT)
- Translation state markers:
  - `#, fuzzy` indicates uncertain/outdated translations.
  - Many entries have empty `msgstr ""` (untranslated in this chunk).
- Format-sensitive entries:
  - `#, c-format` with positional placeholders like `%1$s`, `%2$d`, `%1$llu`.
  - Must preserve placeholder order/count exactly.
- Content patterns in this chunk:
  - CLI help/synopsis/options text.
  - Daemon default path docs (`$XDG_CONFIG_HOME`, `$XDG_RUNTIME_DIR`).
  - Large error/validation corpus (`Invalid...`, `Missing...`, `Failed to...`, migration/device/network/storage/CPU).

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgfmt`, runtime locale loading).
- Libvirt codebase where these `msgid`s originate (via translated logging/help output).
- Locale environment on host (`LANG`, `LC_MESSAGES`) for activation.

**Integration role**
- End-user localization layer across many libvirt subsystems (QEMU/Xen/bhyve/CH, storage, network, auth, migration, snapshots).
- Also serves as a message inventory useful for tracing feature surfaces and error taxonomy.

**Risks**
- Header version drift (`libvirt 6.0.0`/2015 revision vs 2026 POT) suggests stale translations.
- Empty/fuzzy entries can degrade UX (English fallback or uncertain wording).
- `c-format` placeholder mistakes are high-risk (runtime formatting errors or incorrect diagnostics).
- Multi-line help text translation quality directly affects operability of CLI commands.

**Study notes**
- This chunk is an effective map of libvirt operational domains: authorization, lifecycle, device hotplug, migration, NUMA/CPU tuning, storage/network definitions, and parser/validation failures.
- For maintenance review, prioritize:
  - Fuzzy + empty `msgstr` entries.
  - All `c-format` messages with positional parameters.
  - Security/authorization and migration-related strings where precision matters most.
