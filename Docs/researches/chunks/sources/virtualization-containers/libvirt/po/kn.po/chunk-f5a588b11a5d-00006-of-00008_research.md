### `sources/virtualization-containers/libvirt/po/kn.po` (chunk `00006/00008`)

**Purpose**
- This is a Kannada gettext catalog (`.po`) for libvirt user-facing text.
- The chunk is dominated by error/validation messages and virsh help/option strings, especially around missing fields, network/storage/domain operations, migration, QEMU capability parsing, and runtime failures.

**Important symbols/configuration**
- `msgid` = source English string; `msgstr` = Kannada translation.
- `#, fuzzy` marks translations that are approximate/outdated and need review.
- `#, c-format` marks strings with printf-style placeholders (`%1$s`, `%1$d`, etc.); placeholder order/type must stay exact.
- Many entries are translated; some are still empty (`msgstr ""`), indicating untranslated strings in this segment.
- The chunk includes many strict validation phrases (“missing …”, “only … supported”, “not supported …”), which are likely mapped to API/CLI error paths.

**Dependencies**
- gettext toolchain (`msgfmt`, `msgmerge`, `xgettext`) for compile/validation/merge.
- libvirt subsystems generating these IDs: QEMU driver, migration, storage, network, node device, virsh command layer.
- Runtime integration depends on locale selection and message catalog loading.

**Integration role**
- Provides localized diagnostics and command help for Kannada users across libvirt/virsh workflows.
- Helps operators interpret failures in domain lifecycle, networking, storage pools/volumes, snapshots/checkpoints, and capability negotiation.
- Because many strings are low-level errors, translation quality directly affects troubleshooting speed.

**Risks observed in this chunk**
- `fuzzy` entries may be semantically stale versus current `msgid`.
- Empty `msgstr` means fallback to English (incomplete localization coverage).
- `c-format` entries risk runtime formatting errors if placeholders are altered or dropped.
- Chunk ends mid-entry (truncated view), so local continuity/checks cannot be fully validated from this slice alone.

**Study notes**
- Prioritize review of `fuzzy` + empty translations in high-frequency paths (`missing ...`, `not supported ...`, migration/storage/network errors).
- Run format safety checks (`msgfmt --check-format`) to catch placeholder mismatches.
- Compare against the current template (`.pot`) to detect obsolete vs newly introduced IDs.
- For quality pass, cluster-review repeated patterns (e.g., “missing X”, “no Y found”, “only Z supported”) to keep terminology consistent across subsystems.
