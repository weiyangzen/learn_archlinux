# Research: sources/virtualization-containers/qemu/pc-bios/ast27x0_bootrom.bin

Source group: `group-036526-67cdbfdea73e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/pc-bios/QEMU,cgthree.bin`

- **Purpose**
  - Binary OpenBIOS payload for SPARC32 `cgthree` display support in QEMU (README explicitly lists `QEMU,cgthree.bin` under OpenBIOS SPARC32 images).

- **Important symbols / configuration (from embedded strings)**
  - Video params: `openbios-video-width`, `openbios-video-height`, `depth-bits`, `line-bytes`.
  - Mapping ops: `map-in`, `map-out`, `reg`, `address`.
  - Device identity: `cgthree`, `SUNW,501-1415`, `display`.
  - Runtime/display details: `color!`, `monitor-sense`, `cursorshift`, `width`, `height`, `linebytes`, `intr`, charset/manufacturer strings.

- **Dependencies**
  - OpenBIOS firmware/runtime conventions (IEEE 1275 device model).
  - QEMU SPARC machine firmware loading path.
  - Guest firmware/OS that consumes Open Firmware framebuffer nodes.

- **Integration role**
  - Acts as firmware-side framebuffer device logic/data blob so SPARC guests can get early console/video via `cgthree` emulation.

- **Risks**
  - Opaque binary: difficult to audit or patch in-repo.
  - Potential version drift vs OpenBIOS source baseline.
  - Compatibility issues if guest expectations or QEMU device model changes.

- **Study notes**
  - Treat as generated artifact; correlate behavior in OpenBIOS source rather than reverse-engineering bytes.
  - If provenance/version is needed, README says SPARC32 OpenBIOS images were built from SVN revision `1280`.

---

## `sources/virtualization-containers/qemu/pc-bios/QEMU,tcx.bin`

- **Purpose**
  - Binary OpenBIOS payload for SPARC32 `tcx` display support in QEMU (README explicitly lists `QEMU,tcx.bin`).

- **Important symbols / configuration (from embedded strings)**
  - Same base video keys as `cgthree`: width/height/depth/line-bytes plus `map-in`/`map-out`.
  - Device identity: `SUNW,tcx`, `display`, `tcx-8-bit`, `true`.
  - Multiple register tuples (`reg`) and timing-style fields: `vbporch`, `hbporch`, `vsync`, `hsync`, `vfporch`, `hfporch`, `pixfreq`, `vfreq`, `interrupts`.
  - Internal helper string token `_address`.

- **Dependencies**
  - OpenBIOS IEEE-1275 device-node machinery.
  - QEMU SPARC TCX device emulation and firmware handoff.

- **Integration role**
  - Firmware blob enabling TCX framebuffer init/exposure to SPARC guests, including mode/timing metadata.

- **Risks**
  - Binary-only maintenance burden.
  - Timing/mode assumptions may break with emulator or guest changes.
  - Hard to security-review without source mapping.

- **Study notes**
  - Compare against OpenBIOS source/device FCode for authoritative logic.
  - Useful diff target vs `QEMU,cgthree.bin` to isolate TCX-specific register/timing semantics.

---

## `sources/virtualization-containers/qemu/pc-bios/README`

- **Purpose**
  - Provenance and licensing inventory for firmware/ROM artifacts shipped in `pc-bios/`.

- **Important symbols / configuration**
  - Maps artifacts to upstream projects and build references:
    - SeaBIOS, OpenBIOS, SLOF, VOF, iPXE ROM mappings, u-boot hash, skiboot/pnv-pnor creation, edk2 tag, OpenSSL/SoftFloat linkage, OpenSBI, Google `vbootrom`, SeaBIOS-hppa.
  - Explicit SPARC note: `QEMU,tcx.bin` and `QEMU,cgthree.bin` from OpenBIOS SVN `1280`.
  - Explicit AST27x0 note: `ast27x0_bootrom.bin` from `https://github.com/google/vbootrom`.

- **Dependencies**
  - Human/packaging process depends on this file for source traceability and license compliance checks.
  - Links to descriptor/schema path for edk2 images (`pc-bios/descriptors`, `docs/interop/firmware.json`).

- **Integration role**
  - Serves as compliance and maintenance anchor for bundled binary firmware in QEMU tree.

- **Risks**
  - Stale references/hashes can invalidate reproducibility.
  - Inconsistent update discipline across artifacts could create legal/security blind spots.

- **Study notes**
  - Use this as the first checkpoint when auditing any `pc-bios/*` binary.
  - Capture exact tag/hash/date into research metadata when matching binaries to upstream source.

---

## `sources/virtualization-containers/qemu/pc-bios/ast27x0_bootrom.bin`

- **Purpose**
  - Boot ROM binary for ASPEED AST27x0 BMC SoC in QEMU. README says it is a simplified Apache-2.0 ROM from Google `vbootrom`.

- **Important symbols / configuration (inferred from embedded strings)**
  - Build/provenance markers: `git-1c8e951`, `Jan 15 2026`, `09:29:43`, `FW Version`.
  - Boot flow checkpoints: DTB validation (`Valid DTB found...`, `FDT_MAGIC...invalid`), FIT/FMC image discovery, image load/copy logs.
  - Components referenced: `uboot`, `atf`/BL31, `optee`, `ssp`, `tsp`, `fdt`, `caliptra`.
  - Device-tree keys/nodes: `/images`, `/aliases`, `/__symbols__`, `/reserved-memory/...`, `#address-cells`, `#size-cells`, `reg`, `compatible`.
  - Security/integrity style messages: manifest parsing, checksum pass/fail, image ID lookups, reserved-memory checks.
  - PSP-related control messages: release wait/timeout/status.

- **Dependencies**
  - QEMU AST27x0 machine wiring and flash layout.
  - DTB/FIT image formats and ARM trusted boot chain expectations (BL31/TF-A, OP-TEE references).
  - External upstream source (`google/vbootrom`) for maintainable code-level changes.

- **Integration role**
  - Early boot firmware shim that locates/verifies payloads in flash, sets reserved-memory expectations, and transfers control to trusted firmware/bootloader stages.

- **Risks**
  - Binary artifact is large and opaque; difficult local auditing.
  - Security-sensitive path (image validation/boot chain) with high impact if stale or misconfigured.
  - Potential mismatch between embedded expectations (DT nodes, reserved memory, image IDs) and QEMU machine configuration.

- **Study notes**
  - Primary reverse-reference should be upstream `vbootrom` commit/tag matching `git-1c8e951`.
  - For further analysis: extract strings + symbol table (`strings`, `readelf`, `objdump`) and map log messages to source functions.
  - Treat runtime boot logs from QEMU as key observability surface for this blob.

