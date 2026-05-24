### `sources/virtualization-containers/libvirt/po/ru.po` (chunk `2fab354e1fae-00006-of-00007`)

**Purpose**
- Russian localization catalog segment for libvirt/QEMU/virsh messages.
- Contains user-facing diagnostics, capability errors, and CLI help text (`msgid` English source, `msgstr` Russian translation).

**Important symbols/configuration**
- PO structure: `msgid`, `msgstr`, `#, c-format`, and obsolete entries marked `#~`.
- Heavy use of positional format placeholders (`%1$s`, `%2$d`, `%1$zu`), which must stay structurally identical in translations.
- Mix of domains in this chunk:
  - QEMU/guest-agent/QMP query validation (`query-*`, `qom-*`, `qemu-*`).
  - Device/bus constraints (virtio, vhostuser, vCPU hotplug, SGX/SEV, TPM, graphics backends).
  - Storage/network/migration/security/SELinux/AppArmor errors.
  - virsh command descriptions and option help strings.

**Dependencies**
- GNU gettext toolchain (`.po` consumption into `.mo`/runtime catalogs).
- Runtime call sites in libvirt C code that emit these exact `msgid` strings.
- QEMU/libvirt feature matrix drives which messages are reachable.

**Integration role**
- This file is a localization boundary between low-level libvirt/QEMU logic and RU end users.
- It preserves semantic detail of complex validation/capability checks so operators can troubleshoot config/runtime failures.

**Risks observed in this chunk**
- Multiple untranslated entries (`msgstr ""`) remain; RU users will see English fallbacks.
- Format-string safety risk if placeholders are reordered/changed incorrectly in translated strings.
- Terminology consistency risk across very broad feature areas (migration, storage, security, networking).
- Obsolete `#~` entries indicate historical churn; can create maintenance noise if not periodically pruned/reviewed.
- Some translations appear stylistically inconsistent or possibly typo-prone (e.g., spacing/punctuation around technical tokens).

**Study notes**
- Prioritize QA on:
  - Empty `msgstr` lines in active (non-`#~`) entries.
  - All `c-format` messages for placeholder parity.
  - High-impact operator paths: migration, storage pool/volume ops, vCPU hotplug, security labeling.
- Useful follow-up analysis: classify remaining untranslated `msgid`s by subsystem prefix (`qemu`, `query-`, `virtio`, `storage`, `unsupported`, `unable to`) to batch translation/review.
