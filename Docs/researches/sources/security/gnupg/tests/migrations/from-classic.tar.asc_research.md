# Research: sources/security/gnupg/tests/migrations/from-classic.tar.asc

Source group: `group-026496-4b98e38f4d42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/tests/migrations/Makefile.am`
- **Purpose**: Defines how migration tests are built/run in Automake; wires GnuPG migration `.scm` tests into `check` via custom `xcheck`.
- **Important symbols/config**: `required_pgms`, `TESTS_ENVIRONMENT`, `XTESTS`, `TEST_FILES`, `check: xcheck`, `all-local: $(required_pgms)`.
- **Dependencies**: Built binaries `gpg`, `gpg-agent`, `gpgtar`, `gpgscm`; shared automake include `am/cmacros.am`.
- **Integration role**: Entry point for CI/local test execution in this subdir; exports env used by `common.scm` (`objdir`, `abs_top_srcdir`, `EXEEXT`, etc.).
- **Risks**: Custom `check` override workaround is brittle across Automake behavior changes; PATH/env assumptions can cause silent test misrouting.
- **Study notes**: `XTESTS` is source of truth for test discovery (also parsed by `all-tests.scm`).

### `sources/security/gnupg/tests/migrations/all-tests.scm`
- **Purpose**: Dynamically builds test list by parsing `Makefile.am` `XTESTS`.
- **Important symbols/config**: `parse-makefile-expand`, local `expander`, exported `all-tests`.
- **Dependencies**: `makefile.scm` parser utilities and gpgscm test object constructor `test::scm`.
- **Integration role**: Keeps test runner synchronized with Makefile-declared tests without duplicate lists.
- **Risks**: Tight coupling to Makefile syntax and key name (`XTESTS`); parser breakage skips/misloads tests.
- **Study notes**: Useful pattern for avoiding drift between build metadata and Scheme runner metadata.

### `sources/security/gnupg/tests/migrations/common.scm`
- **Purpose**: Shared migration-test harness: tool path setup, fixture unpacking, ephemeral homedir/workdir, and run wrapper.
- **Important symbols/config**: `qualify`, `gpgconf`, `GPG-AGENT`, `GPG`, `GPG-no-batch`, `GPGTAR`, `untar-armored`, `run-test`.
- **Dependencies**: Env from `Makefile.am`; gpgscm helpers (`with-ephemeral-home-directory`, `pipe:*`, `call-check`, `call-popen`, `catch`).
- **Integration role**: Core test infrastructure reused by all migration scenario scripts.
- **Risks**: Relies on environment correctness; socketdir create/remove failures are downgraded to warnings, which can mask host-specific issues.
- **Study notes**: `--agent-program=...|--debug-quick-random` indicates deterministic/fast test mode rather than production entropy behavior.

### `sources/security/gnupg/tests/migrations/extended-pkf.scm`
- **Purpose**: Verifies compatibility/loading of extended private key format fixture.
- **Important symbols/config**: `assert-keys-usable`, expected key IDs `C40FDECF` and `ECABF51D`, `run-test` against `extended-pkf.tar.asc`.
- **Dependencies**: `common.scm` harness; `gpg --list-secret-keys`.
- **Integration role**: Regression coverage for migration/format handling of secret keys in extended PKF state.
- **Risks**: Only checks key presence/usability, not format preservation after mutation (explicit TODO comment notes gap).
- **Study notes**: Good candidate for future write-path assertions (import/edit/export invariants).

### `sources/security/gnupg/tests/migrations/extended-pkf.tar.asc`
- **Purpose**: Armored tar fixture containing a prepared GNUPGHOME-like state for extended PKF test.
- **Important symbols/config**: PGP armored payload intended for `gpg --dearmor` + `gpgtar --extract`; appears to include `private-keys-v1.d`, keyboxes, trustdb.
- **Dependencies**: Consumed by `untar-armored` in `common.scm`.
- **Integration role**: Test data source for `extended-pkf.scm`.
- **Risks**: Opaque blob is hard to review; fixture drift or accidental corruption is difficult to detect without checksum/content validation.
- **Study notes**: Treat as golden regression artifact; inspect via deterministic unpack when auditing.

### `sources/security/gnupg/tests/migrations/from-classic.scm`
- **Purpose**: Tests migration from classic key storage to v2.1+ layout under multiple directory preconditions.
- **Important symbols/config**: `trigger-migration` (`--list-secret-keys`), `assert-migrated` checks marker files and 3 key IDs (`D74C5F22`, `C40FDECF`, `ECABF51D`), three `run-test` scenarios.
- **Dependencies**: `common.scm`; fixture `from-classic.tar.asc`.
- **Integration role**: Primary migration-path regression suite for normal and odd pre-existing `private-keys-v1.d` states.
- **Risks**: Negative/failure-path migration case is missing (also marked TODO); marker filename alternatives suggest historical behavior variance.
- **Study notes**: The permission variant (`"-rwx"` vs `""`) intentionally probes directory mode edge handling.

### `sources/security/gnupg/tests/migrations/from-classic.tar.asc`
- **Purpose**: Armored tar fixture representing classic-era keyring/secret ring data used to trigger migration.
- **Important symbols/config**: Contains legacy-looking artifacts (`pubring.gpg`, `secring.gpg`, `trustdb.gpg`) plus key material.
- **Dependencies**: Decoded/extracted by `common.scm`; consumed by `from-classic.scm`.
- **Integration role**: Canonical legacy input corpus for migration regression tests.
- **Risks**: Large opaque binary fixture; potential hidden assumptions about historical formats and exact key IDs.
- **Study notes**: Central artifact for reproducing migration bugs; keep immutable except deliberate fixture refresh.

### `sources/security/gnupg/tests/migrations/issue2276.scm`
- **Purpose**: Regression test for issue 2276 involving legacy key handling during trustdb/keybox rebuild.
- **Important symbols/config**: Runs `GPG-no-batch --check-trustdb` then verifies `--list-keys alpha`.
- **Dependencies**: `common.scm`; fixture `issue2276.tar.asc`.
- **Integration role**: Ensures migration/check-trustdb path skips problematic legacy key instead of failing globally.
- **Risks**: Focused on one bug shape; may miss related failure modes in mixed legacy datasets.
- **Study notes**: Uses non-batch path intentionally, likely to match original failure behavior.

### `sources/security/gnupg/tests/migrations/issue2276.tar.asc`
- **Purpose**: Armored tar fixture with a keyring containing at least one legacy/problematic key plus valid keys.
- **Important symbols/config**: PGP armored tar; comment indicates dearmor for unpack; supports issue2276 regression scenario.
- **Dependencies**: Unpacked by `untar-armored`; used by `issue2276.scm`.
- **Integration role**: Reproducer dataset for historical trustdb update failure.
- **Risks**: Very large opaque fixture with low observability; if fixture semantics are misunderstood, test can become “pass but irrelevant.”
- **Study notes**: Keep alongside issue reference for traceability; derive metadata docs externally if long-term maintenance is needed.

### `sources/security/gnupg/tests/migrations/run-tests.scm`
- **Purpose**: Local test-suite runner selecting all tests or user-specified test filenames.
- **Important symbols/config**: `tests` filtering from `*args*`, `run-tests`, `load-tests "tests" "migrations"`, explicit `test::scm` mapping for named tests.
- **Dependencies**: gpgscm runtime/test framework.
- **Integration role**: Dispatch layer called by `Makefile.am` `xcheck`.
- **Risks**: Simple `--` argument filtering may ignore future option patterns; assumes test names are direct filenames under migrations dir.
- **Study notes**: Supports targeted debugging by passing explicit test script names.

### `sources/security/gnupg/tests/migrations/setup.scm`
- **Purpose**: Placeholder setup hook for migration test suite.
- **Important symbols/config**: No operational code.
- **Dependencies**: None currently beyond gpgscm script header.
- **Integration role**: Reserved extension point if suite-level pre-test setup becomes needed.
- **Risks**: None now; risk is implicit expectation that setup exists while doing nothing.
- **Study notes**: Safe location for future shared preconditions that should not live in per-test scripts.

