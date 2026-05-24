# Research: sources/virtualization-containers/qemu/configs/devices/mips-softmmu/default.mak

Source group: `group-036119-21c62150636b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/configs/devices/mips-softmmu/common.mak`

**Purpose**
Defines shared build-time device/board configuration knobs for `mips*-softmmu` targets.

**Important symbols / configuration**
- `CONFIG_PCI_DEVICES`
- `CONFIG_TEST_DEVICES`
- `CONFIG_MALTA`

All are shown as commented-out opt-out lines (`...=n`), so this file documents how to disable defaults rather than actively setting them in the current state.

**Dependencies**
- Consumed by other make config fragments (explicitly included by `default.mak` in this work item).
- Depends on QEMU’s config/make system recognizing `CONFIG_*` keys.

**Integration role**
Acts as the common baseline fragment for MIPS softmmu device configs; target-specific default files can include it to inherit standard behavior and optional disable switches.

**Risks**
- Because switches are comments, behavior relies on external defaults; maintainers may assume a setting is active when it is only documented.
- Disabling `CONFIG_MALTA` or device classes can remove expected machine/device coverage from builds if uncommented without broader impact review.

**Study notes**
- “Boards are selected by default” indicates default-on board inclusion policy.
- This file is primarily policy/documentation via commented toggles, not active configuration in its current form.

---

## `sources/virtualization-containers/qemu/configs/devices/mips-softmmu/default.mak`

**Purpose**
Defines the default `mips-softmmu` config entrypoint by including shared settings.

**Important symbols / configuration**
- `include common.mak` is the only operative directive.

**Dependencies**
- Direct dependency on sibling `common.mak`.
- Indirectly depends on everything referenced by `common.mak` (`CONFIG_*` conventions in QEMU build system).

**Integration role**
Serves as a thin target default wrapper so `mips-softmmu` uses the common MIPS softmmu configuration baseline.

**Risks**
- If `common.mak` changes, this file inherits all effects automatically; minimal local override capability here.
- Build failures can occur if include path/layout changes and `common.mak` is not resolvable.

**Study notes**
- This is an aggregation point, not a policy-heavy file.
- Any effective default behavior for `mips-softmmu` must be traced into `common.mak` (and global build defaults).

