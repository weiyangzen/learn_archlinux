# Research: sources/virtualization-containers/podman/test/farm/setup_suite.bash

Source group: `group-034868-1c6da75e9444`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/podman/test/farm/001-farm.bats](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/test/farm/001-farm.bats)
- **Purpose:** End-to-end BATS coverage for `podman farm` behavior: listing farms, building with local-only, remote-only, mixed local+remote, `--cleanup`, `registries.conf`, and `--remote` client flows.
- **Important symbols/configuration:** Uses `FARMNAME`, `FARM_TMPDIR`, `AUTHFILE`, `REGISTRY`, `ROOTLESS_USER`; verifies architecture via `podman info --format '{{.Host.Arch}}'`; validates pushed image with `skopeo inspect`.
- **Dependencies:** `run_podman`/`assert`/`is` helpers (from loaded helper stack), local registry auth, SSH access to `localhost`, and `skopeo`.
- **Integration role:** Acts as system-level contract tests for farm orchestration plus manifest handling and registry push/pull correctness across execution modes.
- **Risks:** Cleanup sensitivity (`manifest rm`, `image prune`), remote SSH assumptions, possible flakiness from shared state and dangling-image checks, and noted unresolved behavior (`FIXME` prune necessity).
- **Study notes:** Track differences between `--local=false`, empty farm behavior, and remote manifest operations (`ManifestAdd`, `ManifestListClear`) to understand expected idempotency.

## [sources/virtualization-containers/podman/test/farm/helpers.bash](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/test/farm/helpers.bash)
- **Purpose:** Per-test setup/teardown wrapper for farm tests.
- **Important symbols/configuration:** Exports `FARM_TMPDIR` via `mktemp`; `setup()` writes a deterministic `Containerfile` (`FROM $IMAGE`, writes `/arch.txt` and `/built.txt`); delegates lifecycle to `basic_setup`/`basic_teardown`.
- **Dependencies:** `../system/helpers.bash` for `basic_setup`, `basic_teardown`, and shared environment like `$IMAGE`.
- **Integration role:** Provides consistent build context for all farm build tests so architecture/time markers exist in built images.
- **Risks:** `FARM_TMPDIR` created at load time (suite-global path) can accumulate cross-test artifacts if not cleaned externally; assumes `$IMAGE` is valid.
- **Study notes:** Verify whether tmpdir lifetime is intentional and whether suite teardown removes it.

## [sources/virtualization-containers/podman/test/farm/setup_suite.bash](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/test/farm/setup_suite.bash)
- **Purpose:** One-time suite bootstrap/cleanup for farm system tests.
- **Important symbols/configuration:** Enforces rootless-compatible `ROOTLESS_USER`; provisions SSH keypair and localhost trust; creates `test-node` connection and `FARMNAME`; starts authenticated local registry (`REGISTRY`, `AUTHFILE`, `PODMAN_LOGIN_*`).
- **Dependencies:** BATS `setup_suite` hooks, helper modules (`helpers`, `helpers.registry`, `helpers.network`), `podman`, `ssh`, `ssh-keygen`, random port/string helpers.
- **Integration role:** Establishes test infrastructure required by `001-farm.bats`: farm node connectivity and push target registry; `teardown_suite` removes farms and stops registry.
- **Risks:** Explicitly documented race on chosen random free port; assumes `podman` in `PATH`; modifies user SSH state (`authorized_keys`); potential environment coupling on localhost SSH behavior.
- **Study notes:** If flakes occur, first inspect port-race window and SSH bootstrap branch (first-run host-key bypass path).

