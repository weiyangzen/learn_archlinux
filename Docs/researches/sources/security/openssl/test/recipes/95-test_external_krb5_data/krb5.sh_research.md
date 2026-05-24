# Research: sources/security/openssl/test/recipes/95-test_external_krb5_data/krb5.sh

Source group: `group-027211-31f75514920b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/95-test_external_krb5_data/krb5.sh`

### Purpose
Shell harness used by OpenSSL external tests to build and run the Kerberos (`krb5`) test suite against the in-tree OpenSSL build, including temporary patch application and automatic cleanup.

### Important symbols / configuration
- `set -ex` (`#!/bin/sh -ex`): fail-fast + command trace for CI visibility.
- `LDFLAGS`: `-L<BLDTOP> -Wl,-rpath,<BLDTOP>` ensures linker and runtime loader use OpenSSL build outputs even if `LD_LIBRARY_PATH` is cleared by krb5 tests.
- `CFLAGS`: include paths for built and source OpenSSL headers.
- `SRC_ABS_TOP`, `DATA_ABS_TOP`: absolute roots for source tree and test data patches.
- `GITLEVEL=$(git rev-parse HEAD)`: captures original krb5 commit before patching.
- `unpatch()` + `trap ... EXIT`: always reset krb5 repo to `GITLEVEL` on exit.
- Patch loop: applies all files in `.../patches/*` via `git am` with temporary user identity.
- Configure flags for krb5:
  - `--with-ldap`
  - `--with-prng-alg=os`
  - `--enable-pkinit`
  - `--with-crypto-impl=openssl`
  - `--with-tls-impl=openssl`

### Dependencies
- Tools: `git`, `autoreconf`, POSIX shell, compiler toolchain, `make`.
- Source layout assumptions:
  - krb5 checkout at `$SRCTOP/krb5`
  - OpenSSL build tree at `$BLDTOP`
  - patch files under `test/recipes/95-test_external_krb5_data/patches/`
- krb5 build system (`autoreconf`, `./configure`, `make`, `make check`).

### Integration role
Bridges OpenSSL CI/test framework with upstream krb5 as an external consumer validation:
1. Patch krb5 for test compatibility.
2. Build krb5 against current OpenSSL artifacts.
3. Run krb5 self-tests (`make check`).
4. Restore krb5 repo state regardless of success/failure.

### Risks / fragility
- `git reset --hard` in `unpatch` is destructive for any local changes inside `krb5`.
- Unquoted variable use in some `cd`/`git am` invocations (low risk here, but path-space fragile).
- Assumes patch ordering from glob expansion is correct and deterministic enough.
- `autoreconf`/`configure` options may break with krb5 upstream changes.
- Runtime-link behavior depends on linker `rpath` semantics across platforms.

### Study notes
- This script validates ABI/API compatibility through a real external project, stronger than unit tests alone.
- Key design choice: embed runtime path in binaries because krb5 tests clear `LD_LIBRARY_PATH`.
- Cleanup via `trap` is central to keeping the krb5 subtree reusable across repeated test runs.

