## `sources/virtualization-containers/qemu/qemu-options.hx` (chunk `00001/00002`)

**Purpose**
- Canonical option-definition source for QEMU system emulation CLI help and docs.
- Uses macro-driven dual output: C-side option metadata/help text and rST documentation text.
- This chunk covers most major CLI families: machine/CPU/accel/topology, storage, display, networking, chardev, boot/kernel, debug/expert, and object creation.

**Important symbols/configuration**
- `DEFHEADING(...)`, `DEF(...)`, `ARCHHEADING(...)`: declare option groups and per-option metadata.
- `SRST`/`ERST`: rST-only blocks; `HXCOMM`: comments ignored by generators.
- `QEMU_OPTION_*` enum tags: stable internal identifiers for parser/help wiring.
- `QEMU_ARCH_*` masks: architecture scoping (`QEMU_ARCH_ALL`, `QEMU_ARCH_I386`, etc.).
- Heavy compile-time gating via `#ifdef CONFIG_*` and platform guards (`CONFIG_SPICE`, `CONFIG_SLIRP`, `CONFIG_POSIX`, `__linux__`, `_WIN32`, etc.).

**Dependencies**
- Build/doc tooling that consumes `.hx` format (explicitly referenced via `docs/devel/docs.rst`).
- Runtime option parser and subsystem backends (KVM/TCG/Xen, block layer, net backends, display backends, chardev backends).
- QMP/QAPI concepts are referenced in text (`query-machines`, `hotpluggable-cpus`, `blockdev-add`, migration channel syntax).

**Integration role**
- Acts as a single source of truth linking:
  - user-visible CLI syntax/help,
  - generated manual sections,
  - option IDs used by parser/runtime dispatch.
- Encodes migration and compatibility guidance directly in option docs (e.g., machine types, RAM backend migration notes, deprecated vs modern storage/network forms).

**Risks / sharp edges**
- Doc/runtime drift risk: defaults and constraints are duplicated in prose and can diverge from implementation.
- Conditional availability risk: many options exist only when specific features/platforms are built in.
- Legacy-option ambiguity: old shortcuts (`-hda/-cdrom/-net/-usbdevice`) coexist with modern forms (`-blockdev/-device/-netdev/-nic`) and can confuse automation.
- Security-sensitive switches are easy to misuse (`-sandbox`, semihosting, SPICE/VNC auth knobs, passthrough TPM, host networking/FD passing).
- Known validation gaps are documented (notably `-audiodev`), implying runtime may continue with degraded behavior.

**Study notes**
- For automation/long-term stability, prefer:
  - storage: `-blockdev` + `-device`,
  - networking: `-netdev` + `-device` or `-nic`,
  - memory/NUMA: `-object memory-backend-*` + `-machine/-numa`.
- Track deprecation/compat controls (`-compat`, legacy shorthand notes) when building management tooling.
- This chunk ends mid “Generic object creation” section (truncated at `filter-buffer`), so object-type coverage is partial here.
