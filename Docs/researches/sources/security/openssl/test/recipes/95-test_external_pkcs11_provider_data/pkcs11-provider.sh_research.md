# Research: sources/security/openssl/test/recipes/95-test_external_pkcs11_provider_data/pkcs11-provider.sh

Source group: `group-027214-aecf7f576fb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/95-test_external_pkcs11_provider_data/pkcs11-provider.sh`

### Purpose
Shell harness for OpenSSL external integration testing against the `pkcs11-provider` project. It patches a local `pkcs11-provider` checkout, builds it with Meson against the current OpenSSL build tree, runs a constrained test suite (`kryoptic`), and restores git state on exit.

### Important symbols and configuration
- `unpatch()` + `trap unpatch EXIT`:
  - Ensures `pkcs11-provider` repo is reset to original commit (`$GITLEVEL`) even on failure.
- Path/environment setup:
  - `SRCTOP`, `BLDTOP` canonicalized with `pwd`.
  - `SRC_ABS_TOP="$PWD/../.."` anchors to OpenSSL tree root.
  - `DATA_ABS_TOP=.../95-test_external_pkcs11_provider_data` for patch inputs.
- Build constraints:
  - Requires in-tree build: exits if `SRCTOP != BLDTOP`.
- Git patch application:
  - Iterates `"$DATA_ABS_TOP"/patches/*` and applies each via `git am` with inline user identity.
- Runtime env for test tooling:
  - `PATH` prepends OpenSSL apps dir.
  - `LD_LIBRARY_PATH` and `OPENSSL_ROOT_DIR` point to current build outputs.
  - `OPENSSL_CONF` explicitly unset.
- Provider build/test dirs:
  - `PKCS11_PROVIDER_SRCDIR=$OPENSSL_ROOT_DIR/pkcs11-provider/`
  - `PKCS11_PROVIDER_BUILDDIR=.../builddir`
- Test execution:
  - `meson setup`, `meson compile ... pkcs11`, then `meson test --suite=kryoptic`.
  - On test failure, dumps `meson-logs/testlog.txt`.

### Dependencies
- External tools: `git`, `meson`, working C toolchain.
- Tree layout assumptions:
  - `pkcs11-provider` exists at `$SRC_ABS_TOP/pkcs11-provider`.
  - Patch files exist under `.../patches/`.
- Dynamic linker behavior depends on `LD_LIBRARY_PATH`.
- Openssl CLI available from built tree (`$BLDTOP/apps/openssl`).

### Integration role
- Acts as an OpenSSL test recipe data script for external-provider validation.
- Bridges OpenSSL CI/test framework with a separate provider codebase by:
  - applying compatibility patches,
  - building provider against local OpenSSL artifacts,
  - running a focused provider test suite.
- Cleanup behavior prevents persistent patch drift in the provider checkout.

### Risks and sharp edges
- Destructive reset in provider repo:
  - `git reset --hard "$GITLEVEL"` discards uncommitted changes in `pkcs11-provider`.
- Patch ordering depends on shell glob expansion; implicit lexicographic order only.
- Unquoted variable uses in some commands (`cd $BLDTOP`, `cat $...`) can misbehave with spaces.
- `LD_LIBRARY_PATH` prepending may mask system libs and create hard-to-debug linkage issues.
- Out-of-tree builds are hard-blocked, reducing flexibility.
- Typo in error string (`pkcsa11-provider`) may hinder searchability/log clarity.
- Deletes `tlsfuzzer/tlsfuzzer` directory as a test-suppression mechanism; assumes safe to remove in-place.

### Study notes
- This script is less a unit test and more an orchestration wrapper for cross-repo compatibility testing.
- Key behavior to track over time: patch set maintenance, Meson invocation flags, and suite selection (`kryoptic` only).
- If reproducing failures, inspect:
  1. patch application logs (`git am` stage),
  2. Meson setup/compile outputs,
  3. `meson-logs/testlog.txt` on suite failure.

