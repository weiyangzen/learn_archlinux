# Research: sources/base-system/openssh-portable/regress/unittests/Makefile.inc

Source group: `group-004295-2f840c1143dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/openssh-portable/regress/unittests/Makefile`

- **Purpose**: Top-level unit-test dispatcher for OpenSSH portable regression unit tests. It defines which unittest subdirectories are part of the build/run graph.
- **Important symbols/configuration**:
  - `SUBDIR=` / `SUBDIR+=`: ordered unittest modules:
    - `test_helper`, `sshbuf`, `sshkey`, `bitmap`, `kex`, `hostkeys`, `utf8`, `match`, `conversion`, `authopt`, `misc`, `sshsig`.
  - `.include <bsd.subdir.mk>`: delegates recursive build logic to BSD make infrastructure.
- **Dependencies**:
  - Implicit dependency on BSD make framework (`bsd.subdir.mk`).
  - Structural dependency on listed subdirectories existing and being buildable.
- **Integration role**:
  - Acts as unittest suite entrypoint for this subtree; build orchestration relies on this file’s `SUBDIR` ordering and membership.
- **Risks**:
  - Missing/renamed subdir silently breaks recursion at build time.
  - Subdir order may matter when helper libraries are produced before consumers (notably `test_helper` appears first, likely intentional).
- **Study notes**:
  - Start traversal from `test_helper` and individual subdir `Makefile`s to map per-test binaries and run targets.
  - Compare with `Makefile.inc` for shared flags/links used by these subdirs.

---

### `sources/base-system/openssh-portable/regress/unittests/Makefile.inc`

- **Purpose**: Shared unittest build configuration fragment: compiler/linker flags, feature toggles, allocator/test environment, and runtime unittest argument synthesis.
- **Important symbols/configuration**:
  - **User toggles**:
    - `UNITTEST_FAST`, `UNITTEST_SLOW`, `UNITTEST_VERBOSE`
    - `UNITTEST_BENCHMARK`, `UNITTEST_BENCH_DETAIL`, `UNITTEST_BENCH_ONLY`
  - **Security/debug/tooling**:
    - `MALLOC_OPTIONS?=CFGJRSUX`, `TEST_ENV`
    - `DEBUG=-g`, `CFLAGS+=-fstack-protector-all`
    - Strict warnings via `CDIAGFLAGS` including `-Werror`.
  - **Crypto/feature switches**:
    - `OPENSSL?=yes` controls `-DWITH_OPENSSL` and `-lcrypto`.
    - `DSAKEY?=yes` declared here (usage likely in consuming makefiles/code).
  - **Paths and includes**:
    - `SSHREL=../../../../../usr.bin/ssh`
    - include dirs for `../test_helper` and SSH source tree.
  - **Link model**:
    - Conditional `libtest_helper` path using `${__objdir}` existence.
    - Always links `-lutil -lm -lfido2 -lcbor -lusbhid`; optional `-lcrypto`.
  - **Runtime unittest CLI assembly**:
    - `UNITTEST_ARGS` built from toggles (`-v`, `-f`/`-F`, `-b`, `-B`, `-O`).
- **Dependencies**:
  - BSD make includes: `bsd.own.mk`, `bsd.obj.mk`.
  - Local helper archive: `libtest_helper.a`.
  - System/libs: `libutil`, `libm`, `libcrypto` (optional), `libfido2`, `libcbor`, `libusbhid`.
  - Source headers from OpenSSH `usr.bin/ssh` tree.
- **Integration role**:
  - Centralizes policy for all unittest subdirs; consumers inherit consistent diagnostics, hardening, link dependencies, and runtime behavior flags.
  - Bridges unit tests with OpenSSH source and test helper library.
- **Risks**:
  - `-Werror` can cause portability friction across compiler versions/platforms.
  - Unconditional FIDO/CBOR/USBHID link requirements may break environments lacking those dev libs.
  - `OPENSSL` default `yes` may diverge from builds targeting non-OpenSSL configurations.
  - `UNITTEST_FAST` vs `UNITTEST_SLOW` is mutually exclusive via `.elif`; simultaneous enable picks `FAST`.
- **Study notes**:
  - Trace where `UNITTEST_ARGS` is consumed (likely per-test run targets) to understand execution semantics.
  - Verify how `DSAKEY` is used downstream.
  - Check each subdir for extra `LDADD/DPADD` overrides and whether they assume OpenSSL/FIDO availability.

