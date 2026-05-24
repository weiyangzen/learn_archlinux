## `sources/virtualization-containers/libvirt/po/it.po` (chunk `00005/00006`)

**Purpose**
- Italian gettext catalog segment for libvirt/virsh/libvirtd/QEMU-facing strings.
- This chunk is dominated by error messages, validation failures, capability gates, and CLI help text.

**Important symbols/configuration**
- PO structure: `msgid` (source English), `msgstr` (Italian translation), flags like `#, c-format`, `#, fuzzy`, and obsolete entries `#~`.
- Heavy use of positional format placeholders (`%1$s`, `%2$d`, `%1$zu`, etc.) that must remain intact and ordered correctly.
- Includes both runtime diagnostics and command-option/help strings (e.g., migration flags, storage/network commands).

**Dependencies visible from text**
- GNU gettext PO workflow (`fuzzy`, obsolete markers).
- Tight coupling to libvirt subsystems referenced in strings: QEMU driver, network, storage pools/volumes, snapshots/checkpoints, migration, node devices, security labeling (SELinux/AppArmor), cgroups, TLS/SASL, virtio/vhost, SEV/SGX.
- Indirect dependency on upstream source string stability: any msgid change invalidates translation match.

**Integration role**
- Localization layer only: does not change behavior, but directly affects operability/debuggability for Italian users and operators.
- Used across CLI (`virsh`) and daemon/hypervisor error surfaces; quality here impacts support triage speed.

**Risks observed in this chunk**
- Many `fuzzy` entries indicate potentially stale or uncertain translations.
- Some untranslated/empty `msgstr` entries are present (falls back to English).
- Placeholder-heavy strings are high risk for formatting/grammar mistakes if `%n$...` tokens drift.
- Inconsistent terminology across repeated domains (network/pool/snapshot/device) can reduce clarity.
- Obsolete `#~` entries show churn; may signal pending cleanup/regeneration needs.

**Study notes**
- Prioritize QA on:
  - `fuzzy` lines,
  - empty `msgstr`,
  - `c-format` entries with multiple positional args.
- Validate terminology consistency for recurring entities: `domain`, `network`, `pool`, `volume`, `snapshot`, `checkpoint`, `hostdev`, `virtio`.
- For future research chunks, compare whether these msgids map to active codepaths or mostly legacy/rare paths.
