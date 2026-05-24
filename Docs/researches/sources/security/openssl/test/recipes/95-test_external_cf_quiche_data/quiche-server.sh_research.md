# Research: sources/security/openssl/test/recipes/95-test_external_cf_quiche_data/quiche-server.sh

Source group: `group-027208-ddfbd6aa7c47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `quiche-build.sh` (sources/security/openssl/test/recipes/95-test_external_cf_quiche_data/quiche-build.sh)

**Purpose**
- Builds Cloudflare `quiche` as an external dependency artifact for OpenSSL’s external QUIC test recipe.

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- `SRCTOP`, `BLDTOP`: normalized to absolute paths via `cd ...; pwd` (expects both env vars to be set).
- `QUICHE_TARGET_PATH="$BLDTOP/quiche"`: dedicated Cargo target directory.
- `cargo build --verbose --target-dir "$QUICHE_TARGET_PATH"` run in `"$SRCTOP/cloudflare-quiche"`.

**Dependencies**
- Shell environment must provide `SRCTOP`, `BLDTOP`.
- Rust toolchain (`cargo`) and a valid `cloudflare-quiche` source tree under `$SRCTOP`.
- Writable build path under `$BLDTOP`.

**Integration role**
- Produces binaries in `$BLDTOP/quiche` (notably debug outputs) consumed by companion runtime script(s), especially `quiche-server.sh`.

**Risks / fragility**
- Unquoted `cd $SRCTOP` / `cd $BLDTOP` may break on spaces or unset vars.
- Assumes default Cargo profile (`debug`) without explicit profile control.
- No dependency/version pinning in script itself; behavior depends on checked-out quiche tree/toolchain.

**Study notes**
- This script is intentionally minimal orchestration glue: path setup + Cargo invocation.
- Output directory convention directly couples to server launcher path expectations.

---

## `quiche-server.sh` (sources/security/openssl/test/recipes/95-test_external_cf_quiche_data/quiche-server.sh)

**Purpose**
- Launches `quiche-server` in background for OpenSSL external QUIC interoperability testing.

**Important symbols / configuration**
- `set -e`: aborts script on failures.
- `SRCTOP`, `BLDTOP`: resolved to absolute paths.
- `QUICHE_TARGET_PATH="$BLDTOP/quiche"`; exits if missing.
- Executes `"$QUICHE_TARGET_PATH/debug/quiche-server"` with:
  - TLS material: `--cert .../servercert.pem`, `--key .../serverkey.pem`
  - QUIC/runtime options: `--disable-gso`, `--http-version HTTP/0.9`, `--no-grease`, `--disable-hystart`
  - Content root: `--root "$SRCTOP"`
- Redirects logs to `quiche_server_log`; writes background PID to `server.pid`.

**Dependencies**
- Built server binary at `$BLDTOP/quiche/debug/quiche-server` (from build script).
- OpenSSL test cert/key files at `$SRCTOP/test/certs/`.
- Shell with job/background support and permission to write log/PID files in current working dir.

**Integration role**
- Runtime half of external quiche test flow: starts peer server endpoint expected by OpenSSL test harness.
- PID file implies downstream teardown/health management by other recipe steps.

**Risks / fragility**
- Hardcoded debug binary path/profile; fails if build profile/layout differs.
- Background process lifecycle is externalized; stale `server.pid` or orphaned process possible if teardown fails.
- Log/PID files are relative paths, sensitive to caller working directory.
- Only checks target directory existence, not executable presence/readiness.

**Study notes**
- Flags suggest deterministic/test-friendly operation (reduced transport feature variance, HTTP/0.9 mode).
- Script is launch-only; supervision/retry/port checks are intentionally out of scope.

