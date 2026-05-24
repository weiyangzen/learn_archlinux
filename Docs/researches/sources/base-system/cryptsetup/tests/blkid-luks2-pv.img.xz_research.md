# Research: sources/base-system/cryptsetup/tests/blkid-luks2-pv.img.xz

Source group: `group-001291-3a59cf80517b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/cryptsetup/tests/00modules-test`
- **Purpose:** Pre-flight environment probe for the cryptsetup test suite: prints host/kernel/FIPS/memory info, binary versions, and device-mapper target availability.
- **Important symbols/config:** `CRYPTSETUP_PATH` override; `pversion()` helper; optional `OPAL2_DEV` probe; exits `77` when non-root (autotest skip convention).
- **Dependencies:** `crypto-check`, `cryptsetup` family binaries, `/proc/sys/crypto/fips_enabled`, `dmsetup`, `modprobe`, `free`, `lsblk`.
- **Integration role:** Often run before heavier tests to expose capability mismatches early and to normalize diagnostics in CI logs.
- **Risks:** Uses unquoted variable paths in places; assumes Linux procfs/sysfs and DM kernel modules; can show false negatives if modules are built-in but `modprobe` behavior differs.
- **Study notes:** Keep this script in sync with new optional components (new mapper targets/plugins), because this is the first place operators look when a run fails.

## FILE: `sources/base-system/cryptsetup/tests/LUKS-d238e48a-0ed3-4169-b841-f26b44693134.tar.xz`
- **Purpose:** Compressed binary fixture archive for tests (contents not inspectable from provided blob).
- **Important symbols/config:** Only identifiable by filename; listed in distribution artifacts.
- **Dependencies:** `xz`/`tar` when extracted by tests or setup logic.
- **Integration role:** Supplies deterministic sample data for compatibility or regression coverage.
- **Risks:** Opaque payload; if corrupted or mismatched version, downstream tests fail non-obviously.
- **Study notes:** To understand exact role, locate scripts that extract/reference this specific filename.

## FILE: `sources/base-system/cryptsetup/tests/Makefile.am`
- **Purpose:** Automake definition for the cryptsetup `tests/` subtree: test list, helper binaries, fixtures, clean rules, and valgrind target.
- **Important symbols/config:** `TESTS` list with feature-gated additions (`VERITYSETUP`, `INTEGRITYSETUP`, token plugins); `EXTRA_DIST` fixture inventory; `check_PROGRAMS`; generated `test-symbols-list.h`; `valgrind-check` orchestration.
- **Dependencies:** Automake/autoconf vars, static linkage to `libcryptsetup`/crypto backend, external tools (`tar`, `xz`, `valgrind`, shell scripts).
- **Integration role:** Canonical CI/local build entrypoint for what gets built, shipped, and executed.
- **Risks:** Large curated test order can hide coupling; feature flags can create coverage gaps across build variants; static linking may mask runtime loader issues.
- **Study notes:** Compare with Meson test definitions to ensure parity; validate `EXTRA_DIST` completeness whenever fixtures/scripts are added.

## FILE: `sources/base-system/cryptsetup/tests/Makefile.localtest`
- **Purpose:** Lightweight non-automake harness to run tests against **system-installed** libraries/binaries.
- **Important symbols/config:** `CPPFLAGS` includes `-DNO_CRYPTSETUP_PATH`; `TESTS` wildcard + explicit APIs; `TESTSUITE_NOSKIP` controls skip semantics; optional plugin test toggles via env.
- **Dependencies:** Host `libcryptsetup` + `libdevmapper`, local helper sources/objects, `generate-symbols-list`.
- **Integration role:** Fast developer sanity-check path without full project build/install.
- **Risks:** Diverges from `Makefile.am` behavior (compiler flags, selected tests, linkage mode), so pass/fail parity is not guaranteed.
- **Study notes:** Useful for reproducing distro/system-library regressions; keep this file aligned with newly added core tests.

## FILE: `sources/base-system/cryptsetup/tests/align-test`
- **Purpose:** LUKS1 alignment and sector/topology behavior regression test across synthetic block devices.
- **Important symbols/config:** `add_device` (`scsi_debug`), `format`, `format_null`, `format_plain`, `dm_crypt_features`; `FAST_PBKDF`; FIPS gating for null-cipher/empty-passphrase paths.
- **Dependencies:** root, `modprobe/rmmod scsi_debug`, `dmsetup`, `cryptsetup`, `crypto-check`, mount/umount, xz/fs image fixtures.
- **Integration role:** Verifies payload/keyslot offset calculations and plain-mode sector-size acceptance under varied logical/physical alignment scenarios.
- **Risks:** Kernel/module timing flakiness (`sleep`, teardown races), environment sensitivity (topology sysfs, FIPS), and heavy reliance on expected numeric offsets.
- **Study notes:** If failures appear, inspect kernel DM sector-size support and `luksDump` parsing assumptions first.

## FILE: `sources/base-system/cryptsetup/tests/align-test2`
- **Purpose:** LUKS2 counterpart to `align-test`, covering alignment plus encryption sector-size and auto-sector selection rules.
- **Important symbols/config:** `format`, `format_fail`, `auto_sector`; dynamic baseline `EXPCT` from actual `luksDump`; supports detached header checks (`HDR`).
- **Dependencies:** same class as `align-test` (root, scsi_debug, dmsetup, cryptsetup, fs image fixtures).
- **Integration role:** Exercises modern LUKS2 offset/sector behavior, including misalignment edge cases and explicit expected-failure paths.
- **Risks:** Many combinatorial scenarios; brittle against kernel behavior changes; comments already note known FIXME/kernel-limit anomalies.
- **Study notes:** When triaging, separate failures in explicit-fail cases (`format_fail`) from baseline calculation (`EXPCT`) drift.

## FILE: `sources/base-system/cryptsetup/tests/all-symbols-test.c`
- **Purpose:** ABI guard verifying all expected `libcryptsetup` symbols (and versions) are resolvable via dynamic loader.
- **Important symbols/config:** `libfile = "libcryptsetup.so.12"` default; `check_dlvsym` + `check_dlsym`; generated include `test-symbols-list.h`; verbosity flags.
- **Dependencies:** `dlopen/dlsym/dlvsym/dlclose`, generated symbol list from `libcryptsetup.sym`.
- **Integration role:** Catches missing exports/version-script regressions before release.
- **Risks:** `dlvsym` checks compile-time gated (`HAVE_DLVSYM`); hardcoded SONAME can need update on ABI bumps.
- **Study notes:** If this fails after symbol map edits, inspect `generate-symbols-list` output first.

## FILE: `sources/base-system/cryptsetup/tests/api-test.c`
- **Purpose:** Comprehensive C API regression suite for libcryptsetup across plain/LUKS1/verity/tcrypt/integrity/wipe/keyslot/resize/suspend paths.
- **Important symbols/config:** Global fixtures/dev names (`DEVICE_*`, `CDEVICE_*`), `_setup/_cleanup`, `RUN_` test functions, `_fips_mode` gates, helper `get_luks_offsets`, extensive `OK_/FAIL_/EQ_` assertions.
- **Dependencies:** root + device-mapper + loop devices, many shell utilities through `_system`, test fixtures (`*.xz`, tar archives), kernel feature availability.
- **Integration role:** Core behavioral contract test for public API semantics and error handling; likely the highest-value regression signal in this directory.
- **Risks:** Highly stateful and environment-coupled; failures can cascade after earlier setup damage; many conditional skips reduce coverage on constrained kernels.
- **Study notes:** For debugging, isolate one `RUN_(...)` block at a time and inspect helper implementations from `test_utils.c` and DM capability probes.

## FILE: `sources/base-system/cryptsetup/tests/api_test.h`
- **Purpose:** Shared API-test harness header: declarations, assertion macros, constants, and device-mapper capability flags.
- **Important symbols/config:** assertion macros (`OK_`, `FAIL_`, `EQ_`, `RUN_`), geometry constants (`TST_SECTOR_SIZE` etc.), `T_DM_*` capability bitmask definitions, loop/dm helper prototypes.
- **Dependencies:** consumed by API/unit tests and helper C files; relies on libcryptsetup types/functions.
- **Integration role:** Central contract for test utilities and consistent failure reporting behavior.
- **Risks:** Duplicate bit definition: `T_DM_INTEGRITY_DISCARDS_SUPPORTED` and `T_DM_INTEGRITY_RESIZE_SUPPORTED` both use bit 23 (intentional comment says same introduced version, but semantically easy to misuse).
- **Study notes:** Review flag aliasing and macro side effects before adding new capability checks.

## FILE: `sources/base-system/cryptsetup/tests/bitlk-compat-test`
- **Purpose:** BitLocker compatibility test for header parsing and read-only activation using archived sample images.
- **Important symbols/config:** `load_vars` from `bitlk-images/images.conf`; `check_dump` validates GUID/cipher/VMK metadata; activation validates mapped FS UUID and SHA256.
- **Dependencies:** `cryptsetup bitlk*` subcommands, root for activation phase, `tar/xz`, `blkid`, `sha256sum`, dmsetup.
- **Integration role:** Protects BitLocker import/decryption compatibility across multiple protector types (passphrase, recovery, startup key, clear key, volume key dump).
- **Risks:** Parsing via grep/cut is format-sensitive; many `[N/A]` branches can silently reduce effective coverage on kernels lacking certain crypto features.
- **Study notes:** Cross-check `images.conf` schema when adding fixtures; this script assumes exact key names and stanza layout.

## FILE: `sources/base-system/cryptsetup/tests/blkid-luks2-pv.img.xz`
- **Purpose:** Compressed binary fixture (likely LUKS2/blkid-related sample image based on filename), not directly inspectable from provided content.
- **Important symbols/config:** Referenced in `EXTRA_DIST`; probably consumed by tests expecting specific blkid/LUKS2 metadata behavior.
- **Dependencies:** `xz` decompression and whichever test extracts/reads it.
- **Integration role:** Deterministic compatibility corpus input.
- **Risks:** Opaque fixture drift/corruption yields hard-to-attribute failures.
- **Study notes:** Locate callsites using `blkid-luks2-pv.img.xz` to document exact expected signatures.

## FILE: `sources/base-system/cryptsetup/tests/blockwise-compat-test`
- **Purpose:** Stress tests `unit-utils-io` blockwise read/write helpers over files, raw block devices, and mounted FS images.
- **Important symbols/config:** `RUN` expectation wrapper (`P`/`F`), `run_all` matrix of length/offset cases, `scsi_debug` provisioning, optional `strace` capture on mismatch.
- **Dependencies:** `unit-utils-io` binary, root for block-device phases, scsi_debug, fs image fixtures, mount tools.
- **Integration role:** Regression net for low-level I/O alignment/EOF semantics used by cryptsetup utility code.
- **Risks:** Known divergent behavior on some filesystems (NFS/O_DIRECT note); high combinatorial count can be slow and flaky on unstable storage backends.
- **Study notes:** Distinguish true failures (`FAILS`) from soft warnings (`WARNS`) when run on non-block files.

## FILE: `sources/base-system/cryptsetup/tests/compat-args-test`
- **Purpose:** CLI argument parser compatibility test using `cryptsetup --test-args` expected pass/fail cases.
- **Important symbols/config:** `exp_pass`/`exp_fail`; large matrix of action+option combinations; embedded comments mark known/legacy “bug” behaviors.
- **Dependencies:** cryptsetup binary with `--test-args`, optional valgrind wrapper.
- **Integration role:** Prevents accidental CLI contract changes and validates option applicability constraints.
- **Risks:** Test encodes current quirks intentionally; when parser is fixed, expectations must be updated or false regressions appear.
- **Study notes:** Treat “bug” commented lines as technical debt map for future behavior cleanup.

## FILE: `sources/base-system/cryptsetup/tests/compat-test`
- **Purpose:** End-to-end CLI compatibility suite (LUKS1/plain operations, key management, resize, detached headers, repair, deferred removal, interactive TTY flows).
- **Important symbols/config:** fixture prep (`prepare` modes), `check` via `differ`, many deterministic passphrases/keys, `FAST_PBKDF_OPT`, extensive numbered scenarios including `expect` scripts.
- **Dependencies:** root (most sections), free loop device, `dmsetup`, `losetup`, `expect`, `xz`, scsi_debug, helper `differ`.
- **Integration role:** Broad user-facing behavior regression suite spanning non-root and privileged paths plus interactive UX prompts.
- **Risks:** Very stateful; fragile around kernel/udev/loop timing; interactive `expect` steps are timing-sensitive (`sleep 0.1` comments acknowledge races).
- **Study notes:** If extending, keep scenario isolation strict (`prepare`/cleanup boundaries) to avoid cross-test contamination.

