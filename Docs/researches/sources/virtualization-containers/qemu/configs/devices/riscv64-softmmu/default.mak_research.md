# Research: sources/virtualization-containers/qemu/configs/devices/riscv64-softmmu/default.mak

Source group: `group-036127-d5f657ee815f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/configs/devices/riscv64-softmmu/default.mak`

- **Purpose**
  - Defines the default device/board build configuration for QEMU’s `riscv64-softmmu` target.
  - Acts as an override file where commented `CONFIG_*` lines can be uncommented to exclude optional components from the build.

- **Important symbols / configuration**
  - `CONFIG_PCI_DEVICES=n`, `CONFIG_TEST_DEVICES=n`: optional device families that can be disabled.
  - Board toggles (all currently enabled by default unless uncommented):  
    `CONFIG_SPIKE`, `CONFIG_SIFIVE_E`, `CONFIG_SIFIVE_U`, `CONFIG_RISCV_VIRT`, `CONFIG_MICROCHIP_PFSOC`, `CONFIG_SHAKTI_C`, `CONFIG_XIANGSHAN_KUNMINGHU`, `CONFIG_MIPS_BOSTON_AIA`.
  - Semantics are important: these are **commented disable switches**, not active settings.

- **Dependencies**
  - Consumed by QEMU’s build/config system for target-specific device selection.
  - Effective only when corresponding board/device implementations exist in the source tree and are wired into the target build rules.

- **Integration role**
  - Serves as a coarse feature gate for target footprint and build matrix size.
  - Lets maintainers quickly trim unused machine/device support for faster or smaller builds.

- **Risks / gotchas**
  - Easy to misread: uncommenting a line here usually **removes** support (`=n`), not adds it.
  - Disabling widely used boards (for example `RISCV_VIRT`) can break downstream test/dev workflows.
  - Presence of `CONFIG_MIPS_BOSTON_AIA` in a RISC-V target config may indicate shared interrupt/AIA plumbing or possible config drift; worth verifying before changing.

- **Study notes**
  - Track where this `default.mak` is included in the build graph to confirm precedence vs other config layers.
  - If auditing platform coverage, map each `CONFIG_*` symbol to its machine source file and CI/test usage before toggling.

