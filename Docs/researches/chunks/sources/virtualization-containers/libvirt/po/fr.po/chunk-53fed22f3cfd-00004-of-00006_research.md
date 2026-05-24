## `sources/virtualization-containers/libvirt/po/fr.po` (chunk `00004/00006`)

### Purpose
This chunk is part of libvirt’s French gettext catalog, mapping English `msgid` strings to French `msgstr` translations for:
- CLI help/options (`virsh`-style command text),
- runtime errors/warnings,
- state/event messages (domain, migration, snapshot, network, storage, device handling).

### Important symbols / structure
- `msgid` / `msgstr`: source string to localized output.
- `#, c-format`: format-sensitive entries using positional placeholders like `%1$s`, `%2$d`, `%1$llu`.
- Multi-line string literals and escaped newlines (`\n`) in event/log messages.
- Several entries have empty `msgstr ""` in this chunk, indicating untranslated strings.

### Dependencies
- GNU gettext PO workflow (`xgettext`/`msgmerge`/`msgfmt`).
- Upstream libvirt code that emits these exact `msgid`s.
- Runtime locale selection (`fr`) in libvirt tools/daemons.

### Integration role
- Provides French UX for libvirt’s operational surface: migration, snapshot lifecycle, block jobs, hostdev, iothreads, guest agent, TLS/SSH, storage backends, and validation/parsing failures.
- Directly affects observability and operator troubleshooting quality in French environments.

### Risks in this chunk
- Placeholder integrity risk: `c-format` entries must preserve type/count/order exactly.
- Partial localization risk: empty `msgstr` entries will fall back to English.
- Terminology consistency risk across repeated technical terms (snapshot/checkpoint, hotplug, backing chain, etc.).
- Error clarity risk if long multi-clause messages are translated inconsistently.

### Study notes
- Review all `#, c-format` entries first (highest breakage impact).
- Diff this chunk against `msgid` for empty translations and placeholder parity.
- Track newer feature vocabulary appearing here (e.g., iothread queue mapping, guest agent timeout variants, migration/capability cache messages) for glossary consistency.
