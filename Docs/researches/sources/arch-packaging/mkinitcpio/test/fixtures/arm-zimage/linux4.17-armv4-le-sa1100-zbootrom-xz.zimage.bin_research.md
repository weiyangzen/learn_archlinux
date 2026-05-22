# Research: sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-xz.zimage.bin

## Purpose
Binary ARM `zImage` fixture used by mkinitcpio tests to validate ARM zImage decompression/extraction behavior for the `xz`-compressed kernel payload variant in a specific configuration matrix point (`linux4.17`, `armv4`, little-endian, `sa1100`, `zbootrom`).

## File Metadata / Provenance
- Path: `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/linux4.17-armv4-le-sa1100-zbootrom-xz.zimage.bin`
- Size: `158984` bytes
- Mode: `-rw-r--r--`
- Type (`file`): `Linux kernel ARM boot executable zImage (little-endian)`
- SHA-256: `ad65d2742ca16e13edf23766ce88521a42daa5e8622606d95a2cb0b9c4d58851`
- Leading bytes (hex sample): repeated `DE AD BE EF` pattern plus structured zImage header-region values.

## Important Symbols / Config Signals
- Encoded in filename and fixture matrix role:
  - `linux4.17`: kernel generation used for this fixture family.
  - `armv4` + `le`: ARMv4 little-endian path.
  - `sa1100` + `zbootrom`: old ARM boot-rom style configuration with non-zero ROM text behavior (per fixture README rationale).
  - `xz`: compression path under test for `_arm_zimage_cat`/`decompress_cat`.
- Synthetic-code marker (`DEADBEEF` fill) indicates intentional machine-code replacement for licensing/safety while preserving file structure for parser logic tests.

## Dependencies
- Consumed by BATS test harness in `sources/arch-packaging/mkinitcpio/test/cases/functions.bats` inside the `decompress_cat ARM zImage` test loop over `test/fixtures/arm-zimage/*.zimage.bin`.
- Behavioral expectations documented by `sources/arch-packaging/mkinitcpio/test/fixtures/arm-zimage/README.adoc`.
- Output is compared against sibling fixture payload `test/fixtures/arm-zimage/image.bin` using `cmp`.

## Integration Role
- One representative data point in a large ARM zImage fixture matrix across kernel versions, compression algorithms, endianness modes, and boot styles.
- Validates that mkinitcpio decompression logic can correctly decode this specific `xz` ARM zImage shape without stderr noise and with payload byte-for-byte equality to canonical `image.bin`.

## Risks
- Binary fixture drift (accidental regeneration or corruption) can create hard-to-diagnose test failures because assertions are byte-exact.
- The filename carries semantic test intent; renaming or moving without corresponding test updates breaks automatic fixture discovery glob.
- Because content is synthetic, it is structurally representative but not fully equivalent to production kernel code paths; edge behavior outside encoded structure could still exist.

## Study Notes
- This fixture is explicitly part of a curated subset from a much larger generated corpus; selection rationale emphasizes parser corner cases (including v4.17-specific GOT/layout traits).
- The binary is intentionally unreadable as source code artifact; useful analysis is metadata- and integration-oriented rather than instruction-level disassembly.
