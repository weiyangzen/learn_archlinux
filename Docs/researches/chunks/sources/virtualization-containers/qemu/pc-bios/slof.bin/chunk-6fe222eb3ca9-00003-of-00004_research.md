## `sources/virtualization-containers/qemu/pc-bios/slof.bin` (chunk `6fe222eb3ca9-00003-of-00004`)

**Purpose (in this chunk)**
- This slice contains core SLOF/Open Firmware runtime logic in Forth for boot-time I/O, NVRAM/envvar handling, boot target selection, client-interface services, ELF loading, and final boot dispatch.
- The latter half of the chunk transitions into ELF-like binary metadata/symbol tables (non-source payload), indicating this is inside a compiled firmware image rather than a plain source file.

**Important symbols/configuration observed**
- Input/console path:
- `term-io-key?`, `key?`, serial/keyboard probing via `device_type`, `key-available?`.
- NVRAM/env management:
- Partition constants (`nvram-partition-type-*`), `get-nv`, `(nvupdate)`, `setenv`, `printenv`, `set-defaults`.
- `nvramrc` execution path via `check-for-nvramrc` and alias mutation helpers (`$nvalias`, `$nvunalias`).
- Boot behavior:
- QEMU properties: `qemu,boot-list`, `qemu,boot-device`, `qemu,boot-menu`, `qemu,boot-kernel`.
- Boot command flow: `read-bootlist`, `boot`, `load`, `go-*` (`go-32-be`, `go-64-be`, LE variants), `boot-menu-start`, `start-it`.
- Client interface:
- `client-voc` words implementing OF client calls (`open`, `close`, `read`, `write`, `call-method`, `finddevice`, `getprop`, `setprop`, `claim`, `release`, etc.).
- RAM/direct boot:
- `direct-ram-boot-base`, `direct-ram-boot-size`, `(boot-ram)`, `check-boot-from-ram`.
- Build/toolchain artifact:
- Embedded string indicates GCC build metadata (`GCC ... 15.2.1 ... 20250808`).

**Dependencies**
- Heavy reliance on Open Firmware primitives: `find-node`, `get-property`, `$call-method`, `set-chosen`, `open-dev`, `close-dev`, `claim/release`, `evaluate`, `CATCH/THROW`.
- QEMU device-tree/chosen properties drive policy.
- Symbol dump references many external C-side routines (`virtio_*`, `usb_*`, `tpm_*`, network stack, ELF helpers), showing tight integration with compiled subsystems outside this Forth text slice.

**Integration role**
- This chunk looks like the control plane between platform firmware policy and lower-level device/loader implementations.
- It bridges:
- User/config state (NVRAM/envvars) -> boot policy.
- QEMU-provided boot hints -> actual boot device order.
- Client/kernel interface calls -> firmware services.
- Loaded image type/endian/mode -> correct `go` trampoline.

**Risks / notable concerns**
- `nvramrc` is evaluated from persisted storage; this is a deliberate but high-impact execution path if storage is tampered with.
- Extensive `evaluate` + dynamic env mutation can create hard-to-debug boot regressions.
- Multiple endian/ELF execution paths increase risk of architecture-specific breakage.
- Memory claim/release bookkeeping (`claim-list`, `elf-release`) is critical; leaks or stale state can destabilize subsequent boots.
- Since this is extracted binary content, context is partial; some referenced words/functions may be defined in other chunks.

**Study notes**
- Treat this as “firmware orchestration logic” rather than pure device drivers.
- For deeper analysis, correlate this chunk with:
- Earlier/later chunks for missing word definitions.
- C symbol implementations for `virtio_*`, `usb_*`, `tpm_*`, `elf_*`.
- QEMU machine/firmware docs for `qemu,*` property semantics.

