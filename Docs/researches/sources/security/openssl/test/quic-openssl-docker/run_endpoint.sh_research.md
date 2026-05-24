# Research: sources/security/openssl/test/quic-openssl-docker/run_endpoint.sh

Source group: `group-027118-55c48c292533`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/quic-openssl-docker/Dockerfile`
- **Purpose:** Builds an interop-test endpoint image that compiles `nghttp3` and OpenSSL QUIC binaries, then runs a role-aware entrypoint for QUIC WG simulation.
- **Important symbols/configuration:**
  - `OPENSSL_URL`, `OPENSSL_BRANCH` build args control source and branch (default `master`).
  - `PKG_CONFIG_LIBDIR` and `LD_LIBRARY_PATH` are extended so runtime/build tools pick the newly installed OpenSSL/libs.
  - OpenSSL configure flags include `enable-sslkeylog`, `enable-fips`, `enable-h3demo`, `enable-hqinterop`, `disable-docs`.
  - Entrypoint is `run_endpoint.sh`.
- **Dependencies:**
  - Base image: `martenseemann/quic-network-simulator-endpoint:latest`.
  - Build tools/packages: `git make gcc perl cmake build-essential autoconf libtool pkg-config libpsl-dev`.
  - Source repos: `ngtcp2/nghttp3`, OpenSSL repo/branch from args.
- **Integration role:** Produces binaries expected by `run_endpoint.sh` (`quic-hq-interop`, `quic-hq-interop-server`, `ossl-nghttp3-demo`, `ossl-nghttp3-demo-server`) and aligns with QUIC interop runner container conventions.
- **Risks:**
  - Uses moving targets (`latest` base image, default OpenSSL `master`) -> non-reproducible builds.
  - `enable-fips` may fail or behave differently depending on platform/toolchain.
  - No pinned commit hashes/signature verification for cloned repos.
- **Study notes:**
  - Check whether the copied `test/quic-openssl-docker/hq-interop/*` paths are stable across branches.
  - If reproducibility matters, pin base image digest + git SHAs.

## `sources/security/openssl/test/quic-openssl-docker/README.md`
- **Purpose:** Documents this directory as a Docker image for QUIC WG interop and local use with `quic-interop-runner`.
- **Important symbols/configuration:**
  - Canonical build tag: `quay.io/openssl-ci/openssl-quic-interop:latest`.
  - Notes tag name is expected by interop tooling.
- **Dependencies:** External services/tools referenced: interop facility (`interop.seemann.io`) and `quic-interop-runner`.
- **Integration role:** Operational handoff doc tying this Dockerfile to the interop ecosystem and naming contract.
- **Risks:**
  - Minimal instructions; omits build prerequisites and branch override examples.
  - Relies on `latest` tag naming, which can hide version drift.
- **Study notes:**
  - Cross-check current interop runner image-name expectations before changing tag conventions.

## `sources/security/openssl/test/quic-openssl-docker/build.info`
- **Purpose:** OpenSSL build-system fragment gating subdirectory inclusion.
- **Important symbols/configuration:**
  - Conditional: `IF[{- !$disabled{hqinterop} -}]`.
  - Includes `SUBDIRS=hq-interop` only when `hqinterop` is enabled.
- **Dependencies:** OpenSSL’s `build.info`/Configure processing and an `hq-interop` subdir.
- **Integration role:** Ensures interop helper binaries are built only when feature flag permits.
- **Risks:**
  - If `hqinterop` is disabled, downstream Docker copy steps depending on these binaries can fail.
- **Study notes:**
  - Verify `enable-hqinterop` in Dockerfile stays aligned with this conditional.

## `sources/security/openssl/test/quic-openssl-docker/run_endpoint.sh`
- **Purpose:** Runtime dispatcher for simulator endpoint; executes client/server behavior per `ROLE` and `TESTCASE`.
- **Important symbols/configuration:**
  - Environment-driven control: `ROLE`, `TESTCASE`, `REQUESTS`, `SERVER_PARAMS`, `CLIENT_PARAMS` (latter two documented, not actively used in script logic).
  - Simulation setup: `/setup.sh`; readiness check for client: `/wait-for-it.sh sim:57832`.
  - Core binaries invoked by testcase:
    - Client: `ossl-nghttp3-demo` (`http3`), `quic-hq-interop` (most others).
    - Server: `ossl-nghttp3-demo-server` (`http3`), `quic-hq-interop-server` (others).
  - TLS/interop env flags: `SSLKEYLOGFILE`, `SSL_CERT_FILE`, `SSL_CERT_DIR`, `SSL_SESSION_FILE`, `SSL_CIPHER_SUITES`, `NO_ADDR_VALIDATE`, `FILEPREFIX`.
- **Dependencies:**
  - Requires binaries installed in image and simulator helper scripts in base image.
  - Expects mounted paths like `/certs`, `/logs`, `/www`, `/downloads`.
  - Uses `sed`, `basename`, shell string parsing for URL host/port extraction.
- **Integration role:** Main execution contract between interop orchestrator and OpenSSL QUIC demo/server tools; maps standardized testcase names to concrete commands/options.
- **Risks:**
  - `reqfile.txt` is appended in several branches and not always cleared first; stale content could leak between runs.
  - URL parsing with `sed` is fragile for edge-case URI formats.
  - `SERVER_PARAMS`/`CLIENT_PARAMS` are ignored despite being declared available.
  - Limited error context on failures (`|| exit 1` only).
- **Study notes:**
  - Confirm testcase naming matches current interop runner matrix.
  - Consider hardening with `set -euo pipefail`, explicit temp-file cleanup, and consistent reqfile initialization.

