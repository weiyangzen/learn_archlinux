# Research: sources/base-system/cryptsetup/tests/reencryption-compat-test

Source group: `group-001298-8cdd95280755`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/cryptsetup/tests/luks2_mda_images.tar.xz](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/luks2_mda_images.tar.xz)
- Purpose: Compressed binary fixture archive for LUKS2 MDA-related tests.
- Important symbols/config: No inspectable symbols in the provided raw bytes; filename implies metadata-area scenarios.
- Dependencies: `xz`/`tar` extraction at runtime by shell tests.
- Integration role: Copied into Meson test workdir and consumed by compatibility/validation scripts.
- Risks/study notes: Opaque artifact; corruption or mismatched generation version can silently break tests. Reproducibility requires provenance of fixture generation scripts.

### [sources/base-system/cryptsetup/tests/luks2_valid_hdr.img.xz](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/luks2_valid_hdr.img.xz)
- Purpose: Compressed “known-good” LUKS2 header image fixture.
- Important symbols/config: Binary content not human-inspectable from dump; semantics inferred from filename.
- Dependencies: `xz` decompression; tools like `cryptsetup luksDump/isLuks` in tests.
- Integration role: Baseline control image for header-validation and negative/positive parsing tests.
- Risks/study notes: If this fixture drifts from expected on-disk format, many tests may fail with misleading parser errors.

### [sources/base-system/cryptsetup/tests/meson.build](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/meson.build)
- Purpose: Central test build/run orchestration for cryptsetup test suite.
- Important symbols/config: `test_files_to_copy`; executables (`api-test`, `vectors-test`, `unit-*`, `all-symbols-test`); env vars (`CRYPTSETUP_PATH`, `LIBCRYPTSETUP_DIR`, `CRYPTSETUP_TESTS_RUN_IN_MESON`, `VALG`); setups (`default`, `valgrind`); suites (`valgrind-only`, `not-in-valgrind`).
- Dependencies: `devmapper`, `libcryptsetup`, `libcrypto_backend`, `dl`, shell test scripts, optional binaries (`cryptsetup`, `veritysetup`, `integritysetup`, token plugins).
- Integration role: Declares all test targets, conditional test inclusion by Meson options, and long non-parallel execution model (`timeout: 14400`, `is_parallel: false`).
- Risks/study notes: Very broad matrix; missing copied fixture files or optional components causes cascading skips/failures. Good entry point for understanding full test topology.

### [sources/base-system/cryptsetup/tests/mode-test](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/mode-test)
- Purpose: Validate cipher/mode/IV compatibility across plain dm-crypt, LUKS1, and LUKS2 paths.
- Important symbols/config: `CIPHERS`, `MODES`, `IVMODES`; `dm_crypt_capi_support`; deterministic checksum in `dmcrypt_check_sum`; CAPIs (`capi:xts(aes)-plain64`) checks.
- Dependencies: root, `losetup`, `dmsetup`, `udevadm`, `sha256sum`, `cryptsetup`, optional `valgrind`.
- Integration role: Exercises mapping table correctness (`dmsetup table`) and `cryptsetup status` normalization, not just open/close success.
- Risks/study notes: Kernel/target capability variance yields `[N/A]`; hardcoded assumptions on dm-crypt behavior and expected checksum make it sensitive to algorithm implementation changes.

### [sources/base-system/cryptsetup/tests/password-hash-test](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/password-hash-test)
- Purpose: Verify `cryptsetup create` passphrase hashing, keyfile semantics, and key length/offset handling.
- Important symbols/config: `crypt_key()` matrix over hash/type/path; expected hex keys from `dmsetup table --showkeys`; tests for `plain`, `sha*`, `ripemd160`, `whirlpool`, `sha3-*`, `sm3`, `stribog512`; keyfile length/offset cases.
- Dependencies: root, `dmsetup`, `cryptsetup`, shell utilities, optional valgrind.
- Integration role: Serves as regression guard for subtle API behavior differences between stdin/password/keyfile modes.
- Risks/study notes: Relies on direct key exposure from dm table; backend hash availability differences produce skips/fragility across distros/kernels.

### [sources/base-system/cryptsetup/tests/reencryption-compat-test](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/reencryption-compat-test)
- Purpose: End-to-end LUKS1 reencryption/decryption compatibility testing, including headers, keyslots, data-shift, and logging paths.
- Important symbols/config: `REENC="$CRYPTSETUP reencrypt"`; hash baselines `HASH1..HASH5`; `FAST_PBKDF`; keyslot checks via `check_slot`; `--new`, `--decrypt`, `--keep-key`, `--reduce-device-size`, detached header flows, resume via UUID.
- Dependencies: root, `dmsetup`, `losetup`, `scsi_debug` module, `wipefs`, `blkid`, `mount`, filesystem images, `crypto-check`, optional valgrind.
- Integration role: High-coverage integration test spanning on-disk metadata transitions and runtime resilience scenarios.
- Risks/study notes: Highly environment-sensitive (kernel modules, FIPS mode, filesystem/mount behavior). Also contains long destructive flows; safest to run only in isolated CI/test hosts.

### [sources/base-system/cryptsetup/tests/run-all-symbols](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/run-all-symbols)
- Purpose: Wrapper to execute `all-symbols-test` against built shared `libcryptsetup.so`.
- Important symbols/config: `LIBCRYPTSETUP_DIR`, target file `libcryptsetup.so`, skip/fail behavior.
- Dependencies: Shared library build artifact and `all-symbols-test` binary.
- Integration role: ABI/symbol exposure verification gate when dynamic builds are enabled.
- Risks/study notes: Skips when shared build unavailable; useful for catching exported-symbol regressions that unit tests miss.

### [sources/base-system/cryptsetup/tests/ssh-test-plugin](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/ssh-test-plugin)
- Purpose: Validate external SSH token plugin lifecycle (add token, dump, unlock, remove/re-add token).
- Important symbols/config: guard `RUN_SSH_PLUGIN_TEST`; user/key setup (`sshtest`, `~/sshtest-key`); `CUSTOM_TOKENS_PATH`; `check_dump()` validates token JSON fields.
- Dependencies: root, running SSH server on localhost, `useradd`, `ssh`, `ssh-keygen`, `sshpass`, `openssl`, `nc`, `cryptsetup-ssh`.
- Integration role: Real integration test for plugin-based key retrieval and token metadata correctness.
- Risks/study notes: Modifies local users and SSH state; intentionally guarded. Risky on shared systems; should run only in disposable test environments.

### [sources/base-system/cryptsetup/tests/systemd-test-plugin](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/systemd-test-plugin)
- Purpose: Validate systemd TPM2 external token path with cryptsetup (enroll/open/addkey/export/import).
- Important symbols/config: guard `RUN_SYSTEMD_PLUGIN_TEST`; optional in-test build of systemd token libs; virtual TPM via `swtpm` + `tpm_vtpm_proxy`; `LD_PRELOAD` with `fake_systemd_tpm_path.so`.
- Dependencies: root, `swtpm`, `swtpm_ioctl`, possibly `git/meson/ninja/pkgconf`, systemd sources, TPM kernel support.
- Integration role: End-to-end interoperability check between cryptsetup token framework and systemd TPM2 token implementation.
- Risks/study notes: Heavyweight and network/build dependent; manipulates modules/processes/filesystem. High flakiness risk outside controlled CI.

### [sources/base-system/cryptsetup/tests/tcrypt-compat-test](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/tcrypt-compat-test)
- Purpose: Parse/open compatibility tests for TrueCrypt/VeraCrypt images, including hidden volumes and system volumes.
- Important symbols/config: `PASSWORD`, `PASSWORD_HIDDEN`, `PIM`; capability filters via `crypto-check`; `tcryptDump`/`tcryptOpen` paths; UUID checks (`DEAD-BABE`, `CAFE-BABE`).
- Dependencies: `cryptsetup`, `crypto-check`, `blkid`, `losetup`, `dmsetup`, root for activation tests, fixture archive `tcrypt-images.tar.xz`.
- Integration role: Broad format-compat regression guard against legacy and VeraCrypt variants.
- Risks/study notes: Extensive conditional N/A behavior based on crypto backend support; depends on partition/loop support for system-volume scenarios.

### [sources/base-system/cryptsetup/tests/test_utils.c](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/test_utils.c)
- Purpose: Shared C utility layer for API/unit tests (assertions, logging, dm/loop helpers, compatibility detection).
- Important symbols/config: globals (`last_error`, `global_log`, `THE_LOOP_DEV`, `t_dm_crypt_flags`); check helpers (`check_ok`, `check_ko`, etc.); dm target builders; loop attach/detach with `LOOP_CONFIGURE` fallback; feature probes (`t_dm_check_versions`).
- Dependencies: `libdevmapper`, kernel ioctls (`BLKGETSIZE64`, loop ioctls), optional keyring syscalls, `libcryptsetup` headers.
- Integration role: Core testing infrastructure; many script/C tests depend on its behavior for setup/teardown and capability gating.
- Risks/study notes: Subtle behavior here affects many tests globally; especially dm version parsing, feature flags, and loop setup fallback logic.

### [sources/base-system/cryptsetup/tests/unit-utils-crypt.c](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/tests/unit-utils-crypt.c)
- Purpose: Unit vectors for crypto naming parsers and hex conversion helpers in `utils_crypt`.
- Important symbols/config: vector tables (`mode_test_vectors`, `integrity_test_vectors`, `null_test_vectors`, `hex_test_vectors`); functions under test (`crypt_parse_name_and_mode`, `crypt_parse_integrity_mode`, `crypt_is_cipher_null`, `crypt_hex_to_bytes`, `crypt_bytes_to_hex`).
- Dependencies: `utils_crypt.h`, `libcryptsetup.h`, standard C runtime.
- Integration role: Fast deterministic unit coverage for parser/canonicalization logic that higher-level scripts rely on.
- Risks/study notes: Good first place to update when adding new cipher/integrity naming rules; missing vectors here can allow parser regressions to slip into integration tests.

