# Research: sources/base-system/systemd/mkosi/mkosi.conf.d/centos-fedora/systemd.prepare

Source group: `group-008470-60acf4b48d2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/mkosi/mkosi.conf.d/centos-fedora/mkosi.conf`

- **Purpose**: mkosi profile fragment for CentOS/Fedora images, defining package composition and a prepare hook for systemd-focused test/build environments.
- **Important symbols/configuration**:
  - `[Match]` with `Distribution=|centos` and `Distribution=|fedora` scopes this fragment to those distros.
  - `[Content]`:
    - `PrepareScripts=systemd.prepare` injects dependency-resolution logic before package install.
    - `VolatilePackages=` enumerates systemd-related packages expected to vary/track development builds.
    - `Packages=` adds broad tooling/test/runtime set (kernel, networking, TPM, crypto, perf, ssh, utilities).
- **Dependencies**:
  - Relies on mkosi config semantics (`Match`, `Content`, volatile package behavior).
  - Runtime/package-manager ecosystem assumptions are Fedora-family (`dnf`, RPM naming).
  - Coupled to external script `systemd.prepare`.
- **Integration role**:
  - Acts as distro-specific baseline in the systemd mkosi tree, ensuring CentOS/Fedora images include enough tooling for integration tests, upgrade tests, and systemd feature coverage.
- **Risks**:
  - Large static package list increases fragility across distro/repo changes and mirror availability.
  - Version skew or package renames can silently break image composition.
  - Inclusion of test-heavy packages may increase build time and image size significantly.
- **Study notes**:
  - `VolatilePackages` here are central to downstream dependency expansion in `systemd.prepare`.
  - Comments indicate explicit test intent (e.g., `python3-zstd` for ukify upgrade/downgrade tests).

---

## `sources/base-system/systemd/mkosi/mkosi.conf.d/centos-fedora/mkosi.prepare`

- **Purpose**: Prepares host-side RPM sets for upgrade/downgrade testing between distro systemd and development systemd versions.
- **Important symbols/configuration**:
  - Early exit on `"$1" == "build"`: this logic only runs in non-build phase.
  - Key vars:
    - `pkgdir=/usr/host-pkgs`
    - `distrover`, `develver` from `dnf repoquery`/`rpm -q`
    - `distromajor`, `develmajor` parsed numeric major versions
    - `deltaver=develmajor-distromajor`
  - Gate logic:
    - Skip if distro too old (`deltaver > 2`) or distro >= devel (`deltaver <= 0`).
  - Package filtering:
    - restrict to `noarch` + `$DISTRIBUTION_ARCHITECTURE`
    - drop debug/standalone packages.
  - Downloads RPMs to:
    - `$BUILDROOT/usr/host-pkgs/distro`
    - `$BUILDROOT/usr/host-pkgs/devel`
- **Dependencies**:
  - Tools: `dnf`, `rpm`, `grep`, bash arithmetic/subshells.
  - Env vars: `BUILDROOT`, `DISTRIBUTION_ARCHITECTURE`.
  - Requires mkosi repo setup where `mkosi` repo should be disabled for distro queries.
- **Integration role**:
  - Supplies curated RPM artifacts used by tests that validate systemd package transitions (upgrade/downgrade scenarios) on CentOS/Fedora builders.
- **Risks**:
  - String/grep-based package matching can be brittle if repoquery output format changes.
  - Version gating by major only may miss incompatible minor/epoch edge cases.
  - Assumes consistent availability of both distro and devel `systemd*` package sets.
- **Study notes**:
  - The architecture filter explicitly guards against accidental `i686` pulls on CentOS 9.
  - `shellcheck` suppression (`SC2086`) is intentional for word-splitting package lists from repoquery.

---

## `sources/base-system/systemd/mkosi/mkosi.conf.d/centos-fedora/systemd.prepare`

- **Purpose**: Expands dependencies for configured volatile systemd packages and installs them into the mkosi image, with optional “required-only” behavior.
- **Important symbols/configuration**:
  - Early exit on `"$1" == "build"`.
  - `PACKAGES` loaded from `"$MKOSI_CONFIG"` via `jq .VolatilePackages[]`.
  - Dependency mode:
    - default `DEP_TYPES=(--requires)`
    - adds `--recommends --suggests` unless `SYSTEMD_REQUIRED_DEPS_ONLY` is set.
  - Core pipeline:
    - `dnf repoquery --latest-limit=1 --arch="$DISTRIBUTION_ARCHITECTURE,noarch" ...`
    - `grep -v` filters out:
      - already-selected package names
      - path-based deps (`/bin`, `/usr`)
      - specific problematic deps (`grubby`, `sdubby`, `libcurl-minimal`)
    - `sort -u | xargs ... mkosi-install`
- **Dependencies**:
  - Tools: `jq`, `dnf repoquery`, `grep`, `sort`, `xargs`, `mkosi-install`.
  - Env vars: `MKOSI_CONFIG`, `DISTRIBUTION_ARCHITECTURE`, `SYSTEMD_REQUIRED_DEPS_ONLY`.
  - Implicitly depends on mkosi metadata behavior (not downloading filelists repo metadata).
- **Integration role**:
  - Bridges static volatile package selection and actual install closure, reducing missing runtime deps in generated CentOS/Fedora images.
- **Risks**:
  - Regex-built exclusion from package names (`IFS=\| ; echo "${PACKAGES[*]}"`) may misbehave if names contain regex metacharacters.
  - Filtering out path-based deps is a workaround; could hide legitimate requirements.
  - Excluding specific packages (`grubby`, `sdubby`, `libcurl-minimal`) is policy-heavy and may drift from upstream dependency realities.
- **Study notes**:
  - Comments document a concrete distro bug/workaround path, indicating this script is tuned for known Fedora-family repoquery behavior.
  - `--latest-limit=1` + explicit arch constraint is critical for reproducible and arch-correct dependency resolution.

