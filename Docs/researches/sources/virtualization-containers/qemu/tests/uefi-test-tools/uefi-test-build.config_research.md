# Research: sources/virtualization-containers/qemu/tests/uefi-test-tools/uefi-test-build.config

Source group: `group-036987-4cbe37f20251`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/uefi-test-tools/LICENSE`
- **Purpose:** Declares licensing for this directory tree: 2-Clause BSD, copyright Red Hat (2019).
- **Important terms:** Redistribution allowed in source/binary with notice retention; explicit warranty/liability disclaimer.
- **Dependencies:** None at runtime; legal dependency for downstream redistribution/compliance.
- **Integration role:** Governs all helper UEFI app sources/artifacts under this subtree.
- **Risks:** Packaging or mirroring without preserving license text/headers creates compliance risk.
- **Study notes:** Treat this as permissive but notice-preserving; check per-file headers if mixing with differently licensed content.

## `sources/virtualization-containers/qemu/tests/uefi-test-tools/Makefile`
- **Purpose:** End-to-end pipeline to build guest-side UEFI test binaries and wrap them into bootable QCOW2 ISO images for multiple QEMU emulation targets.
- **Important symbols/config:**
  - `emulation_targets`: `arm aarch64 i386 x86_64 riscv64 loongarch64`.
  - `uefi_binaries`: currently `bios-tables-test`.
  - `images` target emits `../data/uefi-boot-images/*.iso.qcow2`.
  - `.SECONDARY` preserves `.efi/.fat/.iso.raw` intermediates to avoid timestamp-driven rebuild churn.
  - `map_*_to_uefi` macro chain maps QEMU arch names to UEFI boot filename suffixes (`BOOTAA64.EFI`, etc.).
  - `.NOTPARALLEL` enforces serialized edk2 builds.
- **Dependencies:** `qemu-img`, `genisoimage`, `mkdosfs`, `mtools` (`mmd`, `mcopy`), `stat`, `$(PYTHON)` and `../../roms/edk2-build.py`, edk2 sources under `../../roms/edk2`.
- **Integration role:** Produces version-controlled boot images consumed by QEMU UEFI boot tests; bridges compiled `.efi` into FAT ESP, then ISO, then compressed qcow2.
- **Risks:**
  - Host tool availability/versions can break reproducibility.
  - Architecture mapping macros are fragile if new targets are added incorrectly.
  - Image generation embeds timestamps (partially mitigated by preserved intermediates).
  - Serialization avoids edk2 conflicts but increases build time.
- **Study notes:** Key flow is `EFI -> FAT ESP -> ISO.raw -> ISO.qcow2`; extension to new tests needs both `uefi_binaries` and edk2 module mapping updates.

## `sources/virtualization-containers/qemu/tests/uefi-test-tools/build.sh`
- **Purpose:** Shell wrapper to configure edk2 environment, select toolchain/arch from emulation target, invoke edk2 `build`, and copy resulting `.efi`.
- **Important symbols/config:**
  - Inputs: `edk2_dir dsc_component emulation_target uefi_binary`.
  - Env setup: `PACKAGES_PATH`, `WORKSPACE`, `PYTHON_COMMAND`.
  - Uses helpers from `edk2-funcs.sh`: arch/toolchain/thread-count/cross-env and Tianocore MAKEFLAGS quirk handling.
  - Builds `UefiTestToolsPkg/.../$dsc_component.inf` in `DEBUG` mode; logs to `log/`.
- **Dependencies:** `bash`, edk2 `edksetup.sh`, `build` (BaseTools), `realpath`, helper script `../edk2-funcs.sh`.
- **Integration role:** A direct edk2 build entrypoint for these tools. In this snapshot, `Makefile` calls `edk2-build.py` instead, so `build.sh` may be alternative/legacy unless referenced elsewhere.
- **Risks:**
  - `set -e -u -C` strict mode can fail on subtle env issues.
  - Assumes edk2 layout and helper scripts exist at fixed relative paths.
  - Potential drift if `build.sh` and `edk2-build.py` workflows diverge.
- **Study notes:** Valuable for understanding legacy/manual build semantics and cross-compilation environment decisions even if not primary path.

## `sources/virtualization-containers/qemu/tests/uefi-test-tools/uefi-test-build.config`
- **Purpose:** Declarative per-architecture config consumed by `../../roms/edk2-build.py` for building/copying UEFI test binaries.
- **Important symbols/config:**
  - `[global] core = ../../roms/edk2`.
  - Per-target sections (`build.arm`, `build.aarch64`, `build.loongarch64`, `build.riscv64`, `build.ia32`, `build.x64`).
  - Shared fields: `conf`, `plat`, `dest`, target `arch`.
  - `cpy1` maps built `BiosTablesTest.efi` output to normalized filenames like `bios-tables-test.<target>.efi`.
- **Dependencies:** `edk2-build.py` parser/driver semantics; edk2 package `UefiTestToolsPkg`.
- **Integration role:** Central mapping layer between edk2 architecture/output paths and the Makefile’s expected filenames for downstream image packaging.
- **Risks:**
  - Missing targets vs `Makefile` list would create build gaps.
  - Path/name mismatches in `cpy1` silently break later stages if files aren’t produced where expected.
  - Any edk2 output path convention change requires synchronized config updates.
- **Study notes:** This file is the authoritative arch-output contract for the current Makefile build rule (`--match <target>`).

