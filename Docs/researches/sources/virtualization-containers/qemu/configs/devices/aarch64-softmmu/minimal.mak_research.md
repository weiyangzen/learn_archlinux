# Research: sources/virtualization-containers/qemu/configs/devices/aarch64-softmmu/minimal.mak

Source group: `group-036110-834de68846bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/configs/devices/aarch64-softmmu/default.mak`

**Purpose**
- Defines the default device/board build configuration for QEMU’s `aarch64-softmmu` target.
- Pulls in 32-bit ARM defaults so AArch64 builds retain broad board coverage.

**Important symbols/configuration**
- `include ../arm-softmmu/default.mak`: imports ARM 32-bit default device set.
- Commented opt-outs (`# CONFIG_XLNX_ZYNQMP_ARM=n`, `# CONFIG_XLNX_VERSAL=n`, `# CONFIG_SBSA_REF=n`, `# CONFIG_NPCM8XX=n`): documented as features enabled by default with TCG unless explicitly disabled.
- `CONFIG_VMAPPLE=n`: explicitly disables VMApple support in this default target config.

**Dependencies**
- Hard dependency on sibling config file `../arm-softmmu/default.mak`.
- Behavior of some board options depends on TCG-enabled build paths (as noted in comments).

**Integration role**
- Acts as the primary baseline for AArch64 system emulation device selection.
- Extends ARM defaults rather than redefining everything locally, reducing duplication and keeping AArch64 aligned with ARM board support policy.

**Risks**
- Inherited 32-bit defaults can unintentionally pull legacy surface area into AArch64 builds.
- Commented opt-outs rely on maintainers noticing and uncommenting; easy to miss if build-size/scope reduction is intended.
- Explicit `CONFIG_VMAPPLE=n` may surprise users expecting Apple virtualization support in “default” AArch64 builds.

**Study notes**
- Compare this file with `arm-softmmu/default.mak` to understand the full effective config.
- Track how Kconfig/meson processing treats commented `CONFIG_*=n` lines versus explicit assignments.

---

## FILE: `sources/virtualization-containers/qemu/configs/devices/aarch64-softmmu/minimal.mak`

**Purpose**
- Provides a stripped-down AArch64 device config for minimal VM support.
- Avoids inheriting broad/legacy 32-bit platform features.

**Important symbols/configuration**
- `CONFIG_ARM_VIRT=y`: enables only the `virt` ARM machine class for this minimal profile.
- Header comments clarify intent: minimal machine set, while `virt` still supports 32-bit guests.

**Dependencies**
- Depends on the `ARM_VIRT` machine implementation being available in the build.
- Does not include `../arm-softmmu/default.mak`, intentionally avoiding that dependency chain.

**Integration role**
- Serves as a lean alternative profile for constrained builds (smaller footprint, fewer legacy devices).
- Useful for CI, embedded packaging, or focused virtualization environments needing only `virt`.

**Risks**
- Very limited machine/device coverage can break workloads expecting non-`virt` boards.
- Users may assume “AArch64 support” is broad when this profile is intentionally narrow.
- Future additions to required baseline devices may be missed if not explicitly added here.

**Study notes**
- Validate which tests/machines still pass under this profile versus `default.mak`.
- Map packaging/build targets that consume `minimal.mak` to avoid accidental feature regressions.

