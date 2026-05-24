# Research: sources/virtualization-containers/qemu/roms/config.vga-bochs-display

Source group: `group-036575-b112f7ca35d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/roms/Makefile`
- Purpose: Orchestrates firmware/ROM artifact builds for QEMU and stages outputs into `../pc-bios`.
- Important symbols/configuration: Variant lists (`vgabios_variants`, `pxerom_variants`), PCI ID mappings (`VID`/`DID` target-specific vars), cross-prefix autodetection (`find-cross-*`), `FIRMWARE_EXTRAVERSION`, `EDK2_EFIROM`.
- Dependencies: `seabios`, `ipxe`, `edk2` + BaseTools, `SLOF`, `u-boot`, `skiboot`, `opensbi`, `qboot` (`meson`/`ninja`), `vbootrom`, `seabios-hppa`, `bzip2`, `truncate`, `git`.
- Integration role: Central build entrypoint; feeds QEMU runtime firmware bundle by copying/packaging binaries into `pc-bios`.
- Risks: Cross-toolchain autodetect is PATH-name fragile; hardcoded tool paths and artifact names can break with upstream layout changes; `clean` is broad and can remove many intermediate states.
- Study notes: Trace target families (`bios`, `vgabios`, `pxerom`/`efirom`, `efi`) and how they map to machine/device support.

### `sources/virtualization-containers/qemu/roms/config.seabios-128k`
- Purpose: Minimal SeaBIOS profile for `-M isapc` class usage with 128KB ROM.
- Important symbols/configuration: `CONFIG_ROM_SIZE=128`; many subsystems disabled (`AHCI`, `USB`, `ACPI`, `PCIBIOS`, modern storage/network helpers).
- Dependencies: Consumed by `build-seabios-config-seabios-128k` in Makefile.
- Integration role: Produces legacy-lean BIOS image copied as `pc-bios/bios.bin`.
- Risks: Feature removals may break guests expecting PCI/ACPI/USB or newer storage stacks.
- Study notes: Compare with `256k` and `microvm` configs to understand machine-type capability boundaries.

### `sources/virtualization-containers/qemu/roms/config.seabios-256k`
- Purpose: SeaBIOS config for newer QEMU machine types with larger ROM budget.
- Important symbols/configuration: `CONFIG_ROM_SIZE=256`, `CONFIG_QEMU=y`, `CONFIG_ATA_DMA=n`.
- Dependencies: Used by `build-seabios-config-seabios-256k`.
- Integration role: Builds `pc-bios/bios-256k.bin`.
- Risks: Sparse explicit settings rely on SeaBIOS defaults; default changes upstream can alter behavior.
- Study notes: Track SeaBIOS default diffs across versions when debugging regressions.

### `sources/virtualization-containers/qemu/roms/config.seabios-microvm`
- Purpose: SeaBIOS profile tuned for `microvm` footprint and reduced legacy hardware surface.
- Important symbols/configuration: `CONFIG_ROM_SIZE=128`; many legacy devices off (`ATA`, `FLOPPY`, `PS2PORT`, `USB`, `LPT`, IRQ/timer pieces), `CONFIG_ACPI_PARSE=y`.
- Dependencies: Used by `build-seabios-config-seabios-microvm`.
- Integration role: Produces `pc-bios/bios-microvm.bin`.
- Risks: Minimal hardware expectations; guest/device combinations outside microvm assumptions may fail.
- Study notes: Good reference for “minimal boot firmware” design choices in QEMU.

### `sources/virtualization-containers/qemu/roms/config.vga-ati`
- Purpose: SeaVGABIOS config for ATI PCI VGA ROM.
- Important symbols/configuration: `CONFIG_BUILD_VGABIOS`, `CONFIG_VGA_ATI`, `CONFIG_VGA_PCI`.
- Dependencies: SeaBIOS VGA build path.
- Integration role: Generates `vgabios-ati.bin`.
- Risks: Tied to SeaBIOS VGA backend behavior and PCI VGA expectation.
- Study notes: Contrast with bochs/qxl/virtio/vmware overrides.

### `sources/virtualization-containers/qemu/roms/config.vga-bochs-display`
- Purpose: VGA BIOS for Bochs display device model.
- Important symbols/configuration: `CONFIG_DISPLAY_BOCHS`, PCI VGA enabled.
- Dependencies: SeaBIOS VGABIOS build.
- Integration role: Generates `vgabios-bochs-display.bin`.
- Risks: Device-model-specific assumptions; mismatch with guest-selected display device causes no benefit.
- Study notes: Different from `stdvga` by explicit display backend selection.

### `sources/virtualization-containers/qemu/roms/config.vga-cirrus`
- Purpose: VGA BIOS for Cirrus emulation.
- Important symbols/configuration: `CONFIG_VGA_CIRRUS`, `CONFIG_VGA_PCI=y`.
- Dependencies: SeaBIOS VGABIOS build.
- Integration role: Generates `vgabios-cirrus.bin`.
- Risks: Legacy device path; less relevant for modern guest stacks.
- Study notes: Useful for compatibility testing with older guest OS expectations.

### `sources/virtualization-containers/qemu/roms/config.vga-isavga`
- Purpose: VGA BIOS for ISA-style VGA (non-PCI).
- Important symbols/configuration: `CONFIG_VGA_BOCHS=y`, `CONFIG_VGA_PCI=n`.
- Dependencies: SeaBIOS VGABIOS build path.
- Integration role: Special-cased to copy as `pc-bios/vgabios.bin` (default legacy name).
- Risks: Non-PCI mode can surprise users expecting PCI enumeration behavior.
- Study notes: Makefile explicitly treats `isavga` as canonical legacy vgabios output.

### `sources/virtualization-containers/qemu/roms/config.vga-qxl`
- Purpose: VGA BIOS profile for QXL device with explicit PCI ID override.
- Important symbols/configuration: `CONFIG_OVERRIDE_PCI_ID`, `VGA_VID=0x1b36`, `VGA_DID=0x0100`.
- Dependencies: SeaBIOS VGABIOS build.
- Integration role: Generates `vgabios-qxl.bin` matching QXL IDs.
- Risks: Incorrect IDs would break ROM-device association in guest.
- Study notes: Pattern reused by virtio/vmware configs.

### `sources/virtualization-containers/qemu/roms/config.vga-ramfb`
- Purpose: VGA BIOS for RAM framebuffer mode, non-PCI.
- Important symbols/configuration: `CONFIG_VGA_RAMFB=y`, `CONFIG_VGA_PCI=n`.
- Dependencies: SeaBIOS VGABIOS build.
- Integration role: Generates `vgabios-ramfb.bin`.
- Risks: Limited feature model compared with full PCI VGA devices.
- Study notes: Relevant for very lightweight display initialization paths.

### `sources/virtualization-containers/qemu/roms/config.vga-stdvga`
- Purpose: Default-style standard VGA BIOS profile.
- Important symbols/configuration: `CONFIG_VGA_BOCHS=y`, `CONFIG_VGA_PCI=y`.
- Dependencies: SeaBIOS VGABIOS build.
- Integration role: Generates `vgabios-stdvga.bin`.
- Risks: Generic path may miss device-specific tuning found in override configs.
- Study notes: Baseline comparison point for other VGA variants.

### `sources/virtualization-containers/qemu/roms/config.vga-virtio`
- Purpose: VGA BIOS profile aligned to virtio GPU PCI identity.
- Important symbols/configuration: PCI ID override with `VID=0x1af4`, `DID=0x1050`.
- Dependencies: SeaBIOS VGABIOS build.
- Integration role: Generates `vgabios-virtio.bin` for virtio display devices.
- Risks: Hardcoded IDs require maintenance if device IDs evolve.
- Study notes: Mirrors qxl/vmware override mechanism.

### `sources/virtualization-containers/qemu/roms/config.vga-vmware`
- Purpose: VGA BIOS profile for VMware-compatible VGA ID.
- Important symbols/configuration: PCI ID override `VID=0x15ad`, `DID=0x0405`.
- Dependencies: SeaBIOS VGABIOS build.
- Integration role: Generates `vgabios-vmware.bin`.
- Risks: ID mismatch risk as above; depends on guest probing by PCI IDs.
- Study notes: Another example of one codebase, many ROM identities.

### `sources/virtualization-containers/qemu/roms/configure-seabios.sh`
- Purpose: Small helper to reset and seed SeaBIOS config, then run `oldnoconfig`.
- Important symbols/configuration: Positional `config="$1"`, `make -C seabios clean distclean`, copy to `seabios/.config`.
- Dependencies: Shell, `make`, SeaBIOS tree.
- Integration role: Developer convenience script parallel to Makefile’s per-config build logic.
- Risks: Always cleans/distcleans SeaBIOS, so slow and destructive to incremental local state.
- Study notes: Useful for manual config experiments outside full ROM Makefile targets.

### `sources/virtualization-containers/qemu/roms/edk2-build.config`
- Purpose: Declarative build matrix for EDK2 firmware artifacts across architectures and variants.
- Important symbols/configuration: Global option sets (`opts.common`, secure-boot/SMM opts), NX policy PCD groups, per-build sections (`build.ovmf.*`, `build.armvirt.*`, `build.riscv.*`, `build.loongarch64.*`), copy/pad directives (`cpy*`, `pad*`).
- Dependencies: Consumed by `edk2-build.py`; expects EDK2 package paths/DSCs and final destination `../pc-bios`.
- Integration role: Defines what EDK2 artifacts QEMU distributes and how they are renamed/padded.
- Risks: Security-related knobs (`NETWORK_ALLOW_HTTP_CONNECTIONS`, NX policy variants) are sensitive; wrong pad sizes can break firmware consumers expecting fixed flash sizes.
- Study notes: Read alongside `edk2-build.py` to understand how `opts`, `pcds`, `cpy`, and `pad` are interpreted.

### `sources/virtualization-containers/qemu/roms/edk2-build.py`
- Purpose: Python build orchestrator for EDK2, including environment setup, target filtering, build invocation, artifact copy, and padding.
- Important symbols/configuration: `prepare_env`, `build_one`, `build_basetools`, `pcd_version`, `pcd_release_date`, `--match/--exclude`, `--silent/--no-logs`, rebase-aware `check_rebase`.
- Dependencies: Python3 stdlib, external `build` tool from EDK2, `make`, `git`, `truncate`, installed cross-compilers on PATH.
- Integration role: Invoked by Makefile `efi` and `edk2-basetools` targets; turns `edk2-build.config` into concrete firmware files in `pc-bios`.
- Risks: Environment mutation is extensive (`PATH`, `PACKAGES_PATH`, `WORKSPACE`); cross-prefix detection is heuristic; silent mode can hide context unless logs are preserved.
- Study notes: Key control flow is `main -> prepare_env -> build_basetools -> iterate build.* -> build_one`; copy/pad happens only when `plat` is defined.

### `sources/virtualization-containers/qemu/roms/edk2-version`
- Purpose: Captures pinned EDK2 stable tag/date metadata for reproducible version stamping.
- Important symbols/configuration: `EDK2_STABLE = edk2-stable202408`, `EDK2_DATE = 08/13/2024`.
- Dependencies: Included by Makefile (`-include edk2-version`); generated/updated by `edk2-version` target when `edk2/.git` exists.
- Integration role: Passed into `edk2-build.py` via `--version-override` and `--release-date` for embedded firmware version strings.
- Risks: Stale file if not regenerated after EDK2 updates; non-git source trees may leave placeholder/empty behavior.
- Study notes: Check this file when validating firmware provenance in produced `.fd` images.

