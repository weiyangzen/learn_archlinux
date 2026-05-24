# Research: sources/base-system/cryptsetup/tests/luks2_invalid_cipher.img.xz

Source group: `group-001297-85cede3a533f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/cryptsetup/tests/luks2_invalid_cipher.img.xz`

- **Purpose**
  - Compressed binary test fixture for a LUKS2 image/header variant with an intentionally problematic cipher spec (used to validate failure/compat behavior around kernel cipher driver naming).

- **What is directly knowable from this file**
  - Type: `XZ compressed data, checksum CRC64`.
  - Size: `135,372` bytes compressed, `16.0 MiB` uncompressed, single stream/block (`xz -l`).

- **Important symbols/configuration tied to this file**
  - `HEADER_LUKS2_INV=luks2_invalid_cipher.img` in [compat-test2](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/compat-test2:24) and [compat-test-opal](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/compat-test-opal:19).
  - Main runtime use is test `[44]` in [compat-test2](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/compat-test2:1558), which:
    - decompresses fixture,
    - overlays it into `$IMG`,
    - verifies `luksDump` shows `capi:xts(ecb(aes-generic))-plain64`,
    - expects open test-passphrase success but mapped open failure with message `No known cipher specification pattern`,
    - expects `reencrypt` to fail.

- **Dependencies**
  - Tooling/runtime dependencies: `xz`, `dd`, `cryptsetup`, loop/dm setup from test harness.
  - Kernel capability gate: executed only when `dm_crypt_capi_support` is true.

- **Integration role in build/test system**
  - Copied for Meson test runs via [meson.build](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/meson.build:27).
  - Shipped in automake test assets via [Makefile.am](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/Makefile.am:65), and cleaned as generated/decompressed artifact in [Makefile.am](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/Makefile.am:111).

- **Risks / fragility**
  - Opaque binary fixture: intent is not self-describing without external test logic.
  - Error-text assertion is brittle across wording changes (`grep` on exact phrase).
  - Behavior depends on crypto backend/kernel naming support; test may be skipped or environment-sensitive.

- **Study notes**
  - Treat this as a **golden negative fixture**; analysis should be done through harness behavior and `luksDump`, not by editing bytes directly.
  - If debugging regressions, start at compat-test2 case `[44]` and confirm whether failure mode changed (parse-time vs map-time vs reencrypt path).

