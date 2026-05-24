# Research: sources/base-system/cryptsetup/tests/evil_hdr-stripes_payload_dmg.xz

Source group: `group-001294-85d5d620db18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/cryptsetup/tests/crypto-vectors.c`
- **Purpose:** Central C test program for crypto backend correctness (KDF, hash, HMAC, ciphers, IV generators, base64, UTF conversions, defaults, kernel CAPI checks).
- **Important symbols/config:** `kdf_test_vectors`, `hash_test_vectors`, `hmac_test_vectors`, `cipher_test_vectors`, `cipher_iv_test_vectors`, `base64_test_vectors`, `utf8_16_test_vectors`; test runners (`pbkdf_test_vectors`, `hash_test`, `hmac_test`, `cipher_test`, `cipher_iv_test`, etc.); `ENABLE_AF_ALG` gates kernel CAPI tests; FIPS-aware flags (`can_fail_fips`, `crypt_fips_mode()` checks).
- **Dependencies:** `crypto_backend/crypto_backend.h` API (`crypt_pbkdf`, `crypt_hash_*`, `crypt_hmac_*`, `crypt_cipher_*`, `crypt_storage_*`, `crypt_base64_*`, UTF helpers, default hash macros); libc.
- **Integration role:** Backend validation anchor; catches regressions across supported crypto providers and kernel/userland capabilities.
- **Risks:** Diagnostics in `cipher_iv_test` use `sizeof(pointer)` for expected hash print length (misleading failure output); semantic confusion risk around `crypt_backend_memeq` expectations; large static vectors are maintenance-heavy.
- **Study notes:** Good map of expected algorithm names/modes accepted by backend APIs; includes context-reset behavior checks after `*_final()`.

## `sources/base-system/cryptsetup/tests/cryptsetup-valg-supps`
- **Purpose:** Valgrind suppression rules for known/leaky-but-acceptable allocations in libgcrypt, OpenSSL globals, and loader internals.
- **Important symbols/config:** Named suppression blocks (`leak_in_libgcrypt_00`, `reachable_globals_in_openssl`, libc loader cases).
- **Dependencies:** Valgrind Memcheck, shared library symbol patterns.
- **Integration role:** Stabilizes CI/test runs by filtering expected noise.
- **Risks:** Hardcoded `/lib64/...` patterns may miss other layouts; suppressions can hide real regressions if too broad.
- **Study notes:** Review periodically when distro/library versions change.

## `sources/base-system/cryptsetup/tests/device-test`
- **Purpose:** End-to-end dm-crypt feature compatibility script (perf flags, discard flags, sector-size behavior, persistent LUKS2 flags, disappeared-device handling).
- **Important symbols/config:** `dm_crypt_features()` derives capability flags (`DM_PERF_CPU`, `DM_SECTOR_SIZE`, `DM_KEYRING`, etc.); `PLAIN_OPT`, fast PBKDF options, `format`, `check_sector_size`, `check_io`.
- **Dependencies:** root, `cryptsetup`, `dmsetup`, `modprobe`/`scsi_debug`, `udevadm`, `dd`, kernel dm-crypt feature levels.
- **Integration role:** Validates userspace ↔ kernel contract for runtime options and metadata persistence.
- **Risks:** Kernel/version-sensitive behavior; heavy environment assumptions; destructive to temporary test devices.
- **Study notes:** Script encodes feature matrix by dm-crypt version thresholds; useful reference for expected option availability.

## `sources/base-system/cryptsetup/tests/differ.c`
- **Purpose:** Byte-range differ utility enforcing allowed/required/forbidden changes between two files.
- **Important symbols/config:** Range syntax parser in `check()` (`A/S/R/Ffrom-to`), `print_diff`, mmap helpers.
- **Dependencies:** POSIX file/mmap APIs.
- **Integration role:** Likely helper for tests that verify deterministic vs random header/data regions.
- **Risks:** No explicit bounds check for parsed ranges against file size; malformed ranges can read out of mapped bounds.
- **Study notes:** `R` currently same behavior as `S` (“random” not statistically validated).

## `sources/base-system/cryptsetup/tests/discards-test`
- **Purpose:** Compatibility test for `--allow-discards` with LUKS and plain mappings.
- **Important symbols/config:** Kernel version gate (`check_version` for dm-crypt >= 1.11), status/table checks for discard flag persistence across `resize`.
- **Dependencies:** root, `cryptsetup`, dm-crypt, `scsi_debug`, `dmsetup`.
- **Integration role:** Guards discard flag propagation in userspace and kernel table.
- **Risks:** Highly kernel/module dependent; only validates flags, not actual trim/unmap media effects.
- **Study notes:** Focused smoke test, intentionally lightweight.

## `sources/base-system/cryptsetup/tests/evil_hdr-keyslot_overlap.xz`
- **Purpose:** Compressed malformed header fixture (name indicates keyslot overlap corruption case).
- **Important symbols/config:** Binary `.xz` payload only.
- **Dependencies:** Consuming tests/tools that unpack/use crafted LUKS header images.
- **Integration role:** Negative testing corpus for robust header parser/error handling.
- **Risks:** Opaque binary; provenance/expected failure mode must be documented elsewhere.
- **Study notes:** Decompress and inspect metadata offsets when mapping failure paths.

## `sources/base-system/cryptsetup/tests/evil_hdr-luks_hdr_damage.xz`
- **Purpose:** Malformed/damaged LUKS header fixture.
- **Important symbols/config:** Binary `.xz` payload.
- **Dependencies:** Header parsing test harness.
- **Integration role:** Parser hardening regression input.
- **Risks:** Same as above; cannot infer exact corruption without unpacking.
- **Study notes:** Pair with tests expecting specific error codes/messages.

## `sources/base-system/cryptsetup/tests/evil_hdr-payload_overwrite.xz`
- **Purpose:** Crafted fixture for payload-overwrite/damage scenario.
- **Important symbols/config:** Binary `.xz`.
- **Dependencies:** Negative-path tests.
- **Integration role:** Ensures payload/header boundary protections.
- **Risks:** Opaque artifact lifecycle.
- **Study notes:** Validate that test asserts no unsafe recovery path.

## `sources/base-system/cryptsetup/tests/evil_hdr-small_luks_device.xz`
- **Purpose:** Fixture for too-small-device/LUKS layout invalidity.
- **Important symbols/config:** Binary `.xz`.
- **Dependencies:** LUKS open/dump checks.
- **Integration role:** Capacity/geometry validation coverage.
- **Risks:** Hidden assumptions about minimum sizes.
- **Study notes:** Useful when auditing minimum metadata+payload constraints.

## `sources/base-system/cryptsetup/tests/evil_hdr-stripes_payload_dmg.xz`
- **Purpose:** Fixture for stripe/payload damage combination case.
- **Important symbols/config:** Binary `.xz`.
- **Dependencies:** Consumers that test degraded stripe metadata handling.
- **Integration role:** Negative-case corpus expansion.
- **Risks:** Exact expected behavior not self-describing.
- **Study notes:** Keep linked to explicit test assertions.

## `sources/base-system/cryptsetup/tests/fake_systemd_tpm_path.c`
- **Purpose:** Tiny test shim for `tpm2_find_device_auto`, returning `TPM_PATH` env value.
- **Important symbols/config:** `tpm2_find_device_auto(char **ret)` stub; `getenv("TPM_PATH")`.
- **Dependencies:** libc; test builds that replace/override systemd TPM helper.
- **Integration role:** Deterministic TPM path injection in tests.
- **Risks:** Returns `0` unconditionally; may mask real detection failures.
- **Study notes:** Pure test double; not production behavior.

## `sources/base-system/cryptsetup/tests/fvault2-compat-test`
- **Purpose:** FileVault2 compatibility test (header dump validation + activation checksum/UUID).
- **Important symbols/config:** `produce_dump`, `check_dump`, `check_uuid`, `check_sha256`; uses `fvault2-images.tar.xz`.
- **Dependencies:** `cryptsetup` with fvault2 support, `blkid`, `sha256sum`, `tar`; root for activation phase.
- **Integration role:** Verifies parser/key derivation and mapping correctness against known sample image.
- **Risks:** Relies on exact CLI output formatting for regex extraction.
- **Study notes:** Good reference for expected fvault2 metadata fields and deterministic volume key output.

## `sources/base-system/cryptsetup/tests/fvault2-images.tar.xz`
- **Purpose:** Compressed fixture bundle for fvault2 compatibility tests.
- **Important symbols/config:** Archive extracted into `fvault2-images/`.
- **Dependencies:** `tar` with xz support.
- **Integration role:** Supplies deterministic test media and known passphrases.
- **Risks:** Large opaque binary; fixture drift difficult to review in code review.
- **Study notes:** Track checksums externally for fixture integrity.

## `sources/base-system/cryptsetup/tests/generate-symbols-list`
- **Purpose:** Generates `CHECK_SYMBOL(symbol, version)` lines from symbol version script.
- **Important symbols/config:** Parses `CRYPTSETUP_*` version blocks and `crypt_*` symbols after whitespace/semicolon stripping.
- **Dependencies:** bash string slicing, `tr`.
- **Integration role:** Automates ABI/symbol coverage checks.
- **Risks:** Fragile parser for nonstandard formatting; assumes symbol prefix `crypt_`.
- **Study notes:** Lightweight but format-sensitive; good candidate for stricter parser if version script evolves.

## `sources/base-system/cryptsetup/tests/img_fs_ext4.img.xz`
- **Purpose:** Compressed filesystem image fixture (ext4).
- **Important symbols/config:** Binary `.img.xz`.
- **Dependencies:** Tests that mount/read known ext4 payload through dm mappings.
- **Integration role:** Deterministic content validation after decrypt/activate paths.
- **Risks:** Opaque binary and large diffs.
- **Study notes:** Exact consumer test not shown in this work item.

## `sources/base-system/cryptsetup/tests/img_fs_vfat.img.xz`
- **Purpose:** Compressed filesystem image fixture (vfat).
- **Important symbols/config:** Binary `.img.xz`.
- **Dependencies:** Same pattern as ext4 fixture consumers.
- **Integration role:** Cross-filesystem compatibility sample.
- **Risks:** Same fixture opacity concerns.
- **Study notes:** Consumer linkage not visible here.

## `sources/base-system/cryptsetup/tests/img_fs_xfs.img.xz`
- **Purpose:** Compressed filesystem image fixture (xfs, likely older format).
- **Important symbols/config:** Binary `.img.xz`.
- **Dependencies:** XFS-capable test paths.
- **Integration role:** Filesystem-level payload verification sample.
- **Risks:** Opaque, version-coupled fixture.
- **Study notes:** Pair with xfs5 fixture to compare behavior across XFS generations.

## `sources/base-system/cryptsetup/tests/img_fs_xfs5.img.xz`
- **Purpose:** Compressed filesystem image fixture (xfs v5-era format).
- **Important symbols/config:** Binary `.img.xz`.
- **Dependencies:** Tests expecting xfs5 metadata behavior.
- **Integration role:** Broadens filesystem fixture matrix.
- **Risks:** Same opaque binary maintenance cost.
- **Study notes:** Useful for regressions where kernel/userspace XFS handling changes.

## `sources/base-system/cryptsetup/tests/integrity-compat-test`
- **Purpose:** Comprehensive `integritysetup` compatibility and feature test suite (algorithms, keyed MACs, journal params, resize, metadata modes, inline tags, recalc, deferred removal, legacy flags).
- **Important symbols/config:** Feature discovery (`dm_integrity_features`); helpers `intformat`, `int_error_detection`, `int_journal`, `int_mode`, `test_resize`; many expected SHA256 checks; inline mode via pre-created dm-integrity mapping.
- **Dependencies:** root, `integritysetup`, `dmsetup`, `losetup`, `blockdev`, `hexdump`, `xxd`, kernel dm-integrity capabilities.
- **Integration role:** Main regression net for dm-integrity userspace behavior across kernel versions and modes.
- **Risks:** Very environment-sensitive and long-running; checksum expectations tightly couple to kernel semantics/options.
- **Study notes:** Encodes capability timeline (`DM_INTEGRITY_*` flags) and legacy/new HMAC behavior differences.

## `sources/base-system/cryptsetup/tests/keyring-compat-test`
- **Purpose:** Validates dm-crypt keyring key usage equivalence to raw hex keys and LUKS2 keyring refresh behavior.
- **Important symbols/config:** Uses test keyring (`keyctl`), logon keys of multiple sizes, cipher/mode matrix (`aes-xts`, `aes-cbc-essiv`, optional `serpent-cbc-tcw`), checksum comparison files.
- **Dependencies:** root, dm-crypt keyring support (>=1.15 logic), `keyctl`, `dmsetup`, `sha256sum`, `xxd`, optional FIPS gating.
- **Integration role:** Ensures kernel key references do not alter plaintext semantics and refresh toggles key location correctly.
- **Risks:** Strong dependency on kernel key retention semantics/session keyring setup.
- **Study notes:** Good practical examples of dm table key spec format `:len:type:desc`.

## `sources/base-system/cryptsetup/tests/keyring-test`
- **Purpose:** Focused dm-crypt key spec parser/behavior tests for `user` and `logon` key types, including malformed key descriptors and message ioctl key replacement.
- **Important symbols/config:** Many intentionally broken key strings (`BORKED_KEYS`), suspend/message/resume flows, `dmsetup table --showkeys` assertions.
- **Dependencies:** root, dm-crypt with keyring support, `keyctl`, `dmsetup`.
- **Integration role:** Parser hardening and runtime key replacement coverage.
- **Risks:** Some comments indicate undesirable kernel behavior after bad input (“key gets destroyed”), so this script documents edge fragility rather than fixing it.
- **Study notes:** Valuable corpus for fuzz-like parser edge cases in key descriptor syntax.

## `sources/base-system/cryptsetup/tests/keyring-trusted-test`
- **Purpose:** Tests `cryptsetup --volume-key-keyring` with encrypted and optionally trusted keys, using swtpm-emulated TPM when enabled.
- **Important symbols/config:** `RUN_KEYRING_TRUSTED_TEST` gate; TPM prep (`swtpm`, `tpm2_createprimary`, `tpm2_evictcontrol`); key creation (`keyctl add trusted/encrypted/user`).
- **Dependencies:** root, `keyctl`, `dmsetup`, `cryptsetup`, `encrypted-keys` kernel module; optional `swtpm`, `swtpm_ioctl`, TPM2 tools and modules.
- **Integration role:** Verifies keyring-backed volume keys, status reporting, resize behavior under keyring key source.
- **Risks:** Explicit warning about real TPM interaction; module unload/reload hacks can affect host state.
- **Study notes:** Designed to default-skip trusted-key path unless explicitly requested.

## `sources/base-system/cryptsetup/tests/loopaes-test`
- **Purpose:** loop-AES compatibility checks for `cryptsetup loopaesOpen/Close` across key formats/sizes and offsets, with optional legacy `losetup-aes` cross-validation.
- **Important symbols/config:** key file variants (`KEYv1/2/3`), offsets including `@` form (with `-p 0` semantics), expected SHA256 table by offset.
- **Dependencies:** root, free loop device, `uuencode`, `losetup`, `dmsetup`, `sha256sum`, cryptsetup loopaes support.
- **Integration role:** Protects old loop-AES interoperability behavior.
- **Risks:** Kernel/version gating and external legacy tool optionality; fragile if offset semantics change.
- **Study notes:** Shows direct compatibility oracle pattern via checksum of mapped plaintext.

## `sources/base-system/cryptsetup/tests/luks1-compat-test`
- **Purpose:** LUKS1 image compatibility suite: passphrase verification and activation UUID checks against fixture corpus.
- **Important symbols/config:** Uses `crypto-check` to prune unsupported algorithms/images; handles missing/flawed whirlpool specially; expects mapped UUID `DEAD-BABE`.
- **Dependencies:** `cryptsetup`, `crypto-check`, `blkid`, fixture archive `luks1-images.tar.xz`; root for activation phase.
- **Integration role:** Backward-compatibility guard for historical LUKS1 formats/ciphers/KDF combos.
- **Risks:** Output/exit-code interpretation for whirlpool edge cases can be brittle across library variants.
- **Study notes:** Good example of adaptive test pruning based on runtime crypto capability.

