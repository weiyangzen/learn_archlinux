### `sources/virtualization-containers/qemu/pc-bios/slof.bin` (chunk `786432-994176`, partial tail)

**Purpose**
- This chunk is the tail of a SLOF firmware binary, containing ELF metadata (`.symtab`, `.strtab`, relocation sections) plus large embedded Forth source payloads used at runtime.
- It implements firmware-time device discovery, driver binding, console/framebuffer behavior, storage/network access, PCI setup, RTAS/hypervisor interaction, and optional security measurement paths (TPM/vTPM).

**Important symbols/configuration observed**
- ATA/ATAPI stack (`ide.fs`): `set-regs`, `read-ident`, `find-disks`, `ata-read-blocks`, `atapi-read-blocks`, `#chan=2`, `#dev=2`, timeout logic (`5000 ms` windows), `block-size` switches between `0x200` and `0x800`.
- Terminal/framebuffer (`buffer.fs`, `graphics.fs`): ANSI escape parser (`ansi-esc`), cursor state, deferred draw ops, font pipeline (`default-font.bin`), fb8 renderer/install (`fb8-install`), screen/window geometry.
- PCI core (`pci-device.fs`, `pci-bridge.fs`, `pci-properties.fs`, `pci-config-bridge.fs`, `pci-phb.fs`): BAR sizing/assignment, `assigned-addresses`/`ranges` generation, class-name mapping, bridge probing/walk, DMA window/TCE mapping (`tce-ps=0x1000`), QEMU properties like `qemu,mem-bar-min-align`.
- SCSI core and drivers (`scsi-support.fs`, `scsi-host-helpers.fs`, `scsi-probe-helpers.fs`, `scsi-disk.fs`): CDB builders, retry/sense handling, capacity probing, media readiness logic, disk aliases.
- Runtime FCode evaluator (`evaluator.fs`): token table setup, `byte-load`, branch/compile semantics, local-token support, ROM FCode execution (`pci-find-fcode`, `pci-execute-fcode`).
- RTAS/hypervisor (`rtas.fs`): PCI config access via RTAS calls, power/reboot hooks, quiesce path, RTAS memory staging.
- Device modules for QEMU/virtio/vio/USB/etc.: `qemu-vga.fs`, `e1k.fs`, `virtio-{net,block,scsi,serial,fs}.fs`, `vio-vscsi.fs`, `vio-veth.fs`, `vio-hvterm.fs`, USB keyboard/mouse/storage/hub, vTPM pieces (`vtpm-sml.fs`, `vio-vtpm-cdriver.fs`).
- Utility/update transport: `xmodem.fs`, `update_flash.fs`.

**Dependencies**
- Heavy internal include chaining (`included`) between Forth modules.
- External firmware/runtime primitives: RTAS (`rtas-*`), hypervisor calls (`hv-*`), PCI config helpers, Open Firmware package/property APIs (`$call-parent`, `property`, `open-package`, aliases).
- Hardware/virtual platform assumptions: PCI host bridge model, QEMU-specific chosen properties (`qemu,graphic-*`), virtio transport functions, TPM hooks.

**Integration role**
- This chunk appears to provide most of the platform glue that turns SLOF from a minimal interpreter into a boot-capable firmware stack for virtualized PowerPC: enumerate buses/devices, expose OF device tree nodes/properties, install block/net/console paths, and support boot loaders via aliases and deblocker/disk-label interposition.
- It also sets policy and UX behavior (timeouts, fallback probing, media checks, display defaults, command retries).

**Risks / sharp edges**
- Binary-only context: behavior must be inferred from embedded text; exact control flow/offset linkage is not fully visible in this chunk alone.
- Low-level memory/IO operations (`map-in`, BAR writes, DMA mapping, RTAS config writes) are failure-sensitive; subtle errors can break boot or device visibility.
- Timeouts/retry constants are fixed in several paths (e.g., 5s waits, retry counts), which can be brittle across slow/backed virtual devices.
- Flash and firmware update paths exist (`update-flash`), which are operationally sensitive.
- FCode execution path processes ROM-provided code; robustness depends on token validation and exception paths.

**Study notes**
- For follow-up reverse-engineering, prioritize these modules in order: `pci-phb.fs` → `pci-properties.fs` → `scsi-support.fs`/`scsi-disk.fs` → `evaluator.fs` → selected device drivers (`virtio-*`, `qemu-vga.fs`).
- Build a call/dependency map around `find-disks`, `phb-setup-children`, `scsi-find-disks`, and `pci-execute-fcode`; these are key orchestration entry points visible in this chunk.

