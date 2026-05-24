# Research: sources/security/openssl/test/recipes/95-test_external_oqsprovider_data/oqsprovider-ca.sh

Source group: `group-027213-abea9a10f8d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/recipes/95-test_external_oqsprovider_data/oqsprovider-ca.sh`

**Purpose**
- Helper test script to validate OpenSSL CA flow (`req` -> CSR -> `ca` signing -> `verify`) using an OQS algorithm passed as `$1`.
- Ensures provider-backed key types can be used in both self-signed CA generation and issued cert generation.

**Important symbols / configuration**
- Positional arg: algorithm name (`$1`), required.
- Env vars:
  - `OPENSSL_APP` (required): path to `openssl` executable.
  - `OPENSSL_MODULES` (warn-only): provider module location.
  - `OPENSSL_CONF` (warn-only): config, likely needed for provider activation and CA policy.
  - `DYLD_LIBRARY_PATH`: set from `LD_LIBRARY_PATH` on macOS if absent.
- CA state directory: `tmp/demoCA` with `index.txt`, `serial` initialized to `01`.
- Commands used:
  - `req -x509 -new -newkey ...` for root CA
  - `req -new -newkey ...` for server CSR
  - `ca -batch ... -policy policy_anything ...` for signing
  - `verify -CAfile ...` for chain validation

**Dependencies**
- Shell tools: `mkdir`, `rm`, `touch`, `echo`.
- OpenSSL app configured to load OQS provider modules/config externally.

**Integration role**
- Acts as a scenario test invoked from broader OQS provider test harness.
- Validates end-to-end compatibility of provider algorithms with OpenSSL CA tooling, not just primitive-level operations.

**Risks / caveats**
- Unquoted variable expansions (`$1`, paths) risk breakage with spaces/special chars.
- Uses `-nodes` (unencrypted private keys), acceptable for tests but insecure outside test context.
- `verify` step does not explicitly enforce provider flags; relies on config/env.
- Uses `$?` checks repeatedly instead of `set -e`, making control flow more verbose and easier to miss in edits.

**Study notes**
- Good file to understand minimum CA database setup required by `openssl ca`.
- Compare with provider-loading behavior in config to see when explicit `-provider` flags are needed.

---

## `sources/security/openssl/test/recipes/95-test_external_oqsprovider_data/oqsprovider.sh`

**Purpose**
- Orchestrates external OQS provider integration testing against the just-built OpenSSL tree.
- Creates a minimal local “install” layout, builds pinned `liboqs`, builds `oqs-provider`, then runs provider test scripts.

**Important symbols / configuration**
- Build roots: `SRCTOP`, `BLDTOP`; install staging: `INSTALLTOP=$BLDTOP/oqs-provider/.local`.
- Symlinked local install components:
  - headers from source/build include trees
  - shared libs `libcrypto.so.$SHLIB_VERSION_NUMBER`, `libssl.so.$SHLIB_VERSION_NUMBER`
  - `apps/openssl` binary
- Runtime env:
  - `PATH` prepended with local bin
  - `LD_LIBRARY_PATH` prepended with local lib
  - `OPENSSL_CONF` unset early, later set to `openssl-ca.cnf` for tests
- liboqs bootstrap:
  - clones `open-quantum-safe/liboqs` at branch/tag `0.11.0`
  - builds with `OPENSSL_ROOT_DIR=$INSTALLTOP`
- OQS provider build:
  - `liboqs_DIR=$INSTALLTOP cmake ... -B _build && cmake --build _build`
- Test env exports:
  - `OPENSSL_APP`, `OPENSSL_MODULES`, `OQS_PROVIDER_TESTSCRIPTS`, `OPENSSL_CONF`
- Hotfix behavior:
  - copies local `oqsprovider-ca.sh` into `oqs-provider/scripts/` before running `runtests.sh -V`.

**Dependencies**
- Toolchain: `git`, `cmake`, `make`, POSIX shell utilities.
- Network access for first-time `liboqs` clone.
- Assumes Linux-style `.so` names and `SHLIB_VERSION_NUMBER` availability.

**Integration role**
- Bridge between OpenSSL core test recipe and external oqs-provider project.
- Ensures tests run against the current OpenSSL build artifacts rather than system OpenSSL.
- Encodes compatibility pinning (`liboqs` v0.11.0) to keep provider build reproducible.

**Risks / caveats**
- `set -e` improves fail-fast, but unquoted paths can still misbehave.
- Linux-centric library linking (`.so`) may reduce portability.
- Mutates external tree (`cp` hotfix into `oqs-provider/scripts`), which can hide upstream drift and complicate reproducibility.
- `git clone --depth 1 --branch 0.11.0` hard-pins dependency; good for stability, but may mask newer compatibility/security updates.

**Study notes**
- Key script for understanding OpenSSL external-provider CI coupling.
- Investigate why hotfix copy is needed (“wrong cert validity period”) and whether it should be upstreamed or replaced with a patch step in CI.

