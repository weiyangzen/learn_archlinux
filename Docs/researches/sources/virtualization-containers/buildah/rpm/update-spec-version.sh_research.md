# Research: sources/virtualization-containers/buildah/rpm/update-spec-version.sh

Source group: `group-027308-6f7eb513a89f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/rpm/Makefile`
- **Purpose:** Defines a local `rpm` build target that prepares the spec/tarball and runs `rpmbuild` to produce binary/source RPMs in repo-local directories.
- **Important symbols/config:**
  - `rpm` phony target.
  - Calls `./update-spec-version.sh` via `$(shell ...)` before build.
  - Uses `spectool -g buildah.spec` to fetch/generate sources referenced by spec.
  - Overrides RPM dirs with `--define` so outputs land under `rpm/{RPMS,SRPMS,BUILD}`.
- **Dependencies:** `/usr/bin/bash`, `spectool`, `rpmbuild`, `pwd`, spec file + helper script.
- **Integration role:** Entry point for maintainers doing manual/local packaging outside Packit/dist-git automation.
- **Risks:**
  - `$(shell ...)` is expanded by `make`; side-effect execution here is unusual and can be brittle.
  - Script mutates `buildah.spec`; reminder warns to revert `Version`, `Source0`, `%autosetup` edits before commit.
  - Depends on environment having full RPM toolchain/macros.
- **Study notes:** The workflow is intentionally “mutable local build then clean up,” not a reproducible immutable pipeline.

### FILE: `sources/virtualization-containers/buildah/rpm/buildah.spec`
- **Purpose:** Canonical RPM spec for packaging `buildah` plus a `tests` subpackage.
- **Important symbols/config:**
  - `%global with_debug`, DWZ/debug toggles.
  - Distro gates: `fedora` enables btrfs build deps, Fedora `>=43` enables `sequoia`; `rhel` enables `fips`.
  - `Version: 0` is intentional upstream placeholder; external automation (Packit/dist-git) fills real version.
  - Arch constraints via `ExclusiveArch`.
  - Dynamic Go build tags: `seccomp`, systemd/subid tags, optional `exclude_graphdriver_btrfs`, `libtrust_openssl`, `containers_image_sequoia`.
  - `%gobuild` produces main binary and multiple test helper binaries.
- **Dependencies:**
  - Build: Go toolchain/macros, device-mapper, glib, gpgme, libassuan, sqlite, seccomp, optional btrfs static/devel variants.
  - Runtime: `containers-common-extra`, `libseccomp`; optional `podman-sequoia`.
  - Tests pkg runtime: podman, golang, jq, openssl, ncat, git-daemon, selinux tools, compression tools, etc.
- **Integration role:** Bridges upstream Go source to distro-specific artifacts, feature flags, and CI-consumable test content.
- **Risks:**
  - Manual CFLAGS stripping (`sed` removing flags) can drift from distro hardening expectations.
  - Feature matrix depends on macro presence (`fedora`, `rhel`, `sequoia`, `build_with_btrfs`) and may silently change output.
  - Local script edits to `Version/Source/%autosetup` can leak into commits if not reverted.
  - `LDFLAGS` embeds build timestamp, reducing bit-for-bit reproducibility.
- **Study notes:** Comments state true source lineage is skopeo spec workflow; this file is automation-oriented and not meant to keep a hardcoded upstream version.

### FILE: `sources/virtualization-containers/buildah/rpm/gating.yaml`
- **Purpose:** CI gating policy for allowing package promotion in Fedora and RHEL pipelines.
- **Important symbols/config:**
  - Two `!Policy` docs.
  - Fedora policy applies to `fedora-*` for Bodhi push contexts, requiring `fedora-ci.koji-build.tier0.functional`.
  - RHEL policy applies to `rhel-*` compose gate, requiring `osci.brew-build.tier0.functional`.
- **Dependencies:** Fedora CI/Osci test systems and their named test cases; Koji/Brew build subject metadata.
- **Integration role:** Release-quality gatekeeper tying RPM artifacts to mandatory functional test pass signals.
- **Risks:**
  - Single-test-case gating per policy may miss regressions outside tier0 coverage.
  - Test-case name changes in CI infrastructure would break gating until updated.
- **Study notes:** Policy splits by ecosystem (Bodhi vs compose gate), reflecting distinct Fedora/RHEL release flows.

### FILE: `sources/virtualization-containers/buildah/rpm/update-spec-version.sh`
- **Purpose:** Local helper to rewrite placeholder spec values to current repo version and create a matching source tarball from `HEAD`.
- **Important symbols/config:**
  - `set -eox pipefail` for strict/verbose execution.
  - Reads version from `../define/types.go`, converts `vX.Y-Z` style to RPM-compatible (`X.Y~Z`).
  - Rewrites `Version:`, `Source:`, and `%autosetup` in `buildah.spec`.
  - Generates `rpm/buildah-$VERSION.tar.gz` via `git archive`.
- **Dependencies:** `bash`, `grep`, `cut`, `sed`, `git`.
- **Integration role:** Pre-step used by `Makefile` local RPM target to make spec/tarball coherent for manual builds.
- **Risks:**
  - `grep 'Version = '` is fragile; if source declaration format changes, script breaks or extracts wrong value.
  - In-place `sed -i` edits are stateful and easy to accidentally commit.
  - Assumes execution from `rpm/` directory and specific repo layout.
- **Study notes:** This script is explicitly for local/manual builds; it intentionally diverges from automation where Packit populates versioning.

