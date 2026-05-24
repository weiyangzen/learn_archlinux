# Research: sources/virtualization-containers/skopeo/systemtest/040-local-registry-auth.bats

Source group: `group-037225-1e1809657262`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/systemtest/001-basic.bats`
- **Purpose:** Minimal smoke tests for `skopeo --version`; intended as early failure signal for fundamentally broken builds.
- **Important symbols/configuration:** Overrides `setup()` with no-op (`:`), intentionally bypassing shared setup; gates release-only check with `RELEASE_TESTING=true`.
- **Dependencies:** `bats` test framework, shared `helpers` (`run_skopeo`, `expect_output`), shell regex matching.
- **Integration role:** Baseline precondition suite; validates binary presence/output format before broader network/registry tests run.
- **Risks:** Version regex can drift if CLI output format changes; “no dev” check is string-based and may false-positive on unrelated text.
- **Study notes:** Custom negative-match failure formatter is reused conceptually elsewhere; this file documents expected release hygiene behavior.

## FILE: `sources/virtualization-containers/skopeo/systemtest/010-inspect.bats`
- **Purpose:** Validates `skopeo inspect` behavior across remote/local sources, raw mode, env extraction, manifest lists, no-tags behavior, and missing-image errors.
- **Important symbols/configuration:** Uses `remote_image` fixtures on `quay.io`; compares local vs remote fields via `jq`; includes explicit expected patterns table (`END_EXPECT`).
- **Dependencies:** Network access to quay images, `jq`, `find/xargs/grep`, Go toolchain (`go env GOARCH`) for platform expectation, shared helpers.
- **Integration role:** Core semantic verification for metadata parity and edge-case handling in `inspect`, including regression guard for PR #708.
- **Risks:** External image mutability and registry/network flakiness; assumptions about output shape (`RepoTags`, `Layers`) may break with API/CLI evolution.
- **Study notes:** Good example of table-driven assertions in shell; checks both positive-path parity and architecture-mismatch failure contract.

## FILE: `sources/virtualization-containers/skopeo/systemtest/020-copy.bats`
- **Purpose:** Broad coverage of `skopeo copy` transport flows and flags: `dir`, `oci`, compression, manifest format, tags, shared blobs, archive/storage, SIF.
- **Important symbols/configuration:** `setup()` runs `standard_setup` + `start_registry reg`; many tests use local registry `localhost:5000` with TLS verification disabled for local transport.
- **Dependencies:** Podman/registry container runtime, `jq`, `diff`, `grep`, optional `fakeroot`, shared helpers and local testdata.
- **Integration role:** Main end-to-end copy compatibility suite across source/destination transport backends and option matrix.
- **Risks:** Heavy reliance on remote `quay.io` images; skipped known bug #651 leaves gap; rootless cleanup path (`podman unshare rm`) is environment-sensitive.
- **Study notes:** Round-trip equivalence (`diff -urN`) is a strong invariant; zstd check validates both blob magic bytes and OCI media type metadata.

## FILE: `sources/virtualization-containers/skopeo/systemtest/030-local-registry-tls.bats`
- **Purpose:** Verifies push/pull/inspect/delete against local registry using generated TLS certs and explicit cert-dir options.
- **Important symbols/configuration:** `start_registry --with-cert --enable-delete=true`; client cert trust material expected under `$TESTDIR/client-auth`.
- **Dependencies:** OpenSSL (indirectly via helper), Podman local registry, shared helper commands.
- **Integration role:** Security-path validation for TLS-enabled local registry operations.
- **Risks:** Self-signed cert handling and cert-dir assumptions can break on host TLS behavior differences.
- **Study notes:** Complements auth tests by isolating transport security from credential security.

## FILE: `sources/virtualization-containers/skopeo/systemtest/040-local-registry-auth.bats`
- **Purpose:** Tests authenticated registry flows using inline creds, podman login session creds, explicit `--src/--dest-creds`, and `--authfile`.
- **Important symbols/configuration:** Dynamic `testpassword`; temporarily rebinds `XDG_RUNTIME_DIR` to isolate auth.json; checks expected failure modes (`authentication required`, `manifest unknown`).
- **Dependencies:** Podman login/logout/authfile behavior, local registry with htpasswd auth, shared helpers.
- **Integration role:** Verifies skopeo credential resolution precedence and interoperability with Podman-managed auth.
- **Risks:** Environment coupling around `XDG_RUNTIME_DIR`/netns cleanup; exact error strings may vary by backend/version.
- **Study notes:** Clear negative/positive test sequencing makes this a useful reference for auth debugging and CLI UX expectations.

## FILE: `sources/virtualization-containers/skopeo/systemtest/050-signing.bats`
- **Purpose:** End-to-end signature workflow tests: signing policy enforcement, wrong-key/wrong-passphrase failures, signature removal, standalone sign/verify, digest consistency.
- **Important symbols/configuration:** Creates ephemeral GPG homedir and keys (`alice`, `bob`), passphrase files, custom `registries.d` sigstore path, strict `policy.json` with `reject` default.
- **Dependencies:** GPG/gpg-agent/gpgconf, Podman registry, skopeo build with signing support, `awk`, shared helpers.
- **Integration role:** High-value trust-chain coverage across production-like signature policy and verification paths.
- **Risks:** Crypto tooling/version variance (gpgme vs Sequoia message differences already accounted for); flaky behavior if agent state not cleanly reset.
- **Study notes:** `kill_gpg_agent` is critical for deterministic passphrase tests; table-driven push/fetch policy cases are strong for future extension.

## FILE: `sources/virtualization-containers/skopeo/systemtest/060-delete.bats`
- **Purpose:** Confirms `skopeo delete` removes image manifest from registry and subsequent inspect fails.
- **Important symbols/configuration:** Starts registry with delete enabled; verifies pre-delete manifest type via raw inspect output grep.
- **Dependencies:** Local registry container, shared helper functions, network path to seed image.
- **Integration role:** Focused regression test for delete API path and post-delete visibility semantics.
- **Risks:** Expected failure code (`2`) and message semantics could shift with backend changes.
- **Study notes:** Minimal but useful lifecycle check (`copy -> inspect -> delete -> inspect fail`).

## FILE: `sources/virtualization-containers/skopeo/systemtest/070-list-tags.bats`
- **Purpose:** Tests `list-tags` on remote docker registry repository and local `docker-archive` tar fixture.
- **Important symbols/configuration:** Uses `quay.io/libpod/alpine_labels` and `testdata/docker-two-images.tar.xz`.
- **Dependencies:** Network access for remote tag listing; archive parsing support in skopeo.
- **Integration role:** Validates discovery/metadata command across two transport types.
- **Risks:** Remote repository tag set may evolve; test currently asserts only broad substrings to reduce brittleness.
- **Study notes:** Good lightweight check that avoids local registry setup overhead.

## FILE: `sources/virtualization-containers/skopeo/systemtest/080-sync.bats`
- **Purpose:** Verifies `skopeo sync --dry-run` outputs planned copy actions and summary counts.
- **Important symbols/configuration:** Uses `--src docker --dest dir --scoped`; checks rendered source/destination mapping string.
- **Dependencies:** Network source accessibility; helper wrappers; no local registry needed.
- **Integration role:** Covers non-mutating planning mode and user-facing reporting for sync operations.
- **Risks:** Output text assertions are formatting-sensitive if CLI wording changes.
- **Study notes:** Dry-run validation is valuable for UX contract and safe-preview workflows.

## FILE: `sources/virtualization-containers/skopeo/systemtest/helpers.bash`
- **Purpose:** Shared test harness: tempdir lifecycle, command runner with timeout/exit checks, output assertions, registry bootstrap, random data utility.
- **Important symbols/configuration:** `SKOPEO_BINARY`, `SKOPEO_TIMEOUT`, `REGISTRY_FQIN`; `run_skopeo` supports expected RC override including `'?'`; `start_registry` supports auth/TLS/delete options.
- **Dependencies:** `timeout`, `podman`, `openssl`, `htpasswd`, shell TCP check (`/dev/tcp`), coreutils, bats runtime globals.
- **Integration role:** Central infrastructure layer for all `.bats` files; defines failure diagnostics and environment setup conventions.
- **Risks:** Environment-sensitive assumptions (cgroup detection, runtime workaround, tool availability); heavy reliance on exact shell behavior and external binaries.
- **Study notes:** Most debugging signal comes from this file’s logging/diagnostic formatting; understanding `expect_output` option parsing is key for reading tests.

## FILE: `sources/virtualization-containers/skopeo/systemtest/make-noarch-manifest`
- **Purpose:** Utility script to build/push a manifest list image with intentionally exotic `os/arch/variant` for inspect edge-case testing.
- **Important symbols/configuration:** `imgname=notmyarch`, date-based `imgtag`; creates scratch image then manifest entry with `--os amigaos --arch mc68000 --variant 1000`.
- **Dependencies:** Buildah CLI (`from/copy/commit/manifest`), temporary files, local container storage.
- **Integration role:** Produces fixture image consumed by inspect test for manifest-list platform mismatch behavior.
- **Risks:** Manual workflow and cleanup warnings (`podman images` “barf catastrophically” note) indicate operational fragility.
- **Study notes:** Script documents provenance embedded into image (`README` + script copy), useful for reproducible fixture regeneration.

## FILE: `sources/virtualization-containers/skopeo/systemtest/run-tests`
- **Purpose:** Simple wrapper to run bats tests by filename or substring shortcut.
- **Important symbols/configuration:** Resolves `TEST_DIR`, initializes `TESTS`, maps CLI args: exact `*.bats` or glob `*$i*.bats`, then runs `bats $TESTS`.
- **Dependencies:** `bats` executable and shell globbing behavior.
- **Integration role:** Developer convenience entrypoint for targeted or full systemtest execution.
- **Risks:** Unquoted glob expansion and ambiguous substring matches can select unintended files.
- **Study notes:** Minimal orchestration only; no env bootstrap beyond path selection.

