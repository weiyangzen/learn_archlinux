# Research: sources/base-system/cryptsetup/tests/compatimage.img.xz

Source group: `group-001292-00360f7ecb59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/cryptsetup/tests/compat-test-opal](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/compat-test-opal)

- **Purpose:** End-to-end compatibility/regression test for `cryptsetup` LUKS2 on OPAL2 hardware (`--hw-opal` and `--hw-opal-only`), including keyslots, tokens, keyring integration, detached headers, PBKDF settings, suspend/resume, and blocked reencryption paths.
- **Important symbols/configuration:**  
  `OPAL2_DEV`, `OPAL2_PSID_FILE` (required), `OPAL2_ADMIN_PIN`, `FAST_PBKDF_OPT`, `prepare()/remove_mapping()/fail()`, `reset_device_psid*()`, `setup_luks2_env()`, token helpers, keyring helpers, `test_device*()` helpers, and many numbered test cases `[0]..[47]`.
- **Dependencies:** `cryptsetup`, `dmsetup`, `dd`, `grep/sed/cut`, optional `valgrind` + `valg.sh`, optional `keyctl`, kernel keyring support, root privileges, and a real OPAL-capable block device.
- **Integration role:** Hardware-focused complement to generic compatibility tests; validates OPAL-specific behavior and safeguards that software reencryption/encryption operations are rejected on OPAL-managed layouts.
- **Risks:** Destructive operations (`luksFormat`, `luksErase`, PSID factory reset) can wipe real hardware if `OPAL2_DEV` is wrong; high environment sensitivity (FIPS mode, kernel/keyring capabilities); relies on exact CLI exit semantics.
- **Study notes:** Compare with `compat-test2` to separate generic LUKS2 assertions from OPAL-only assertions; pay special attention to keyring-linking and token flows, which are replicated in both suites with different backing devices.

## FILE: [sources/base-system/cryptsetup/tests/compat-test2](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/compat-test2)

- **Purpose:** Broad compatibility test suite for LUKS1/LUKS2 behavior on loop/scsi-debug devices, covering formatting, offsets, sector sizes, key management, conversion, tokens, keyring, metadata variants, detached headers, resize/status, interactive retries, and locking behavior.
- **Important symbols/configuration:**  
  `LOOPDEV`, image fixtures (`compatimage.img.xz`, `compatv10image.img.xz`), `FAST_PBKDF_OPT`, `FAST_PBKDF_ARGON_OPT`, key/token constants, `prepare()/remove_mapping()/fail()`, feature-detection helpers (`dm_crypt_*`), keyring helpers, expect-based helpers (`expect_unlocked_keyslot`, `expect_retried_unlocked_keyslot`), and numbered cases `[0]..[52]`.
- **Dependencies:** Root, free loop device (`losetup`), `cryptsetup`, `dmsetup`, `xz`, optional `keyctl`, optional `expect`, optional `valgrind`, optional `scsi_debug` kernel module (`modprobe/rmmod`).
- **Integration role:** Main regression harness for cryptsetup compatibility semantics across many CLI and metadata edge cases; provides baseline behavior checks that OPAL tests mirror/extend.
- **Risks:** Highly destructive to test images/devices; kernel-module side effects (`scsi_debug`, `dm-crypt` unload attempts); brittle against environment differences (missing tools, kernel feature gates, FIPS constraints).
- **Study notes:** This script encodes expected user-visible contract details (exit codes, prompts, token/keyring precedence, metadata sizing rules). It is a strong source for behavioral specs not obvious from API docs.

## FILE: [sources/base-system/cryptsetup/tests/compatimage.img.xz](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/compatimage.img.xz)

- **Purpose:** Compressed binary fixture used by compatibility tests as a prebuilt LUKS image baseline.
- **Important symbols/configuration:** No source-level symbols (binary data). Referenced in `compat-test2` via `xz -cd compatimage.img.xz > $IMG`.
- **Dependencies:** `xz` decompression and scripts that consume the produced raw image.
- **Integration role:** Provides deterministic starting state for tests that require specific on-disk metadata/layout history rather than freshly formatted volumes.
- **Risks:** Opaque fixture; content assumptions live in tests, not human-readable form. Corruption or silent replacement can invalidate many test expectations.
- **Study notes:** To analyze internals, decompress and inspect with `cryptsetup luksDump`, `blkid`, and hexdump tooling; this file alone is not directly reviewable as text/source.

