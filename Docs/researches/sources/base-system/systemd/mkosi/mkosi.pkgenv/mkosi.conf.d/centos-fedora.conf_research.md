# Research: sources/base-system/systemd/mkosi/mkosi.pkgenv/mkosi.conf.d/centos-fedora.conf

Source group: `group-008538-3a9357c94650`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/mkosi/mkosi.pkgenv/mkosi.conf.d/arch.conf`

- **Purpose:** Selects Arch-specific systemd packaging source for mkosi package-environment builds.
- **Important symbols/config:**
  - `[Match] Distribution=arch`
  - `[Build] Environment` exports:
    - `GIT_URL=https://gitlab.archlinux.org/archlinux/packaging/packages/systemd.git`
    - `GIT_BRANCH=main`
    - `GIT_COMMIT=15cb472a...`
    - `PKG_SUBDIR=arch`
- **Dependencies:** Reachability of Arch GitLab repo and existence of pinned commit on `main`.
- **Integration role:** Provides distro-targeted upstream packaging metadata so mkosi can fetch a reproducible packaging snapshot for Arch.
- **Risks:**
  - Commit pin can go stale vs current Arch packaging expectations.
  - Branch/commit divergence can break update workflows if commit is GC’d or rewritten.
- **Study notes:** Verify how `PKG_SUBDIR=arch` maps to local build scripts and whether commit updates are automated or manual.

## `sources/base-system/systemd/mkosi/mkosi.pkgenv/mkosi.conf.d/centos-fedora.conf`

- **Purpose:** Shared packaging source definition for Fedora and CentOS, except hyperscale profile.
- **Important symbols/config:**
  - `[Match] Distribution=|fedora`, `Distribution=|centos`, `Profiles=!hyperscale`
  - `[Build] Environment`:
    - `GIT_URL=https://src.fedoraproject.org/rpms/systemd.git`
    - `GIT_BRANCH=rawhide`
    - `GIT_COMMIT=207e2d0044...`
    - `PKG_SUBDIR=fedora`
- **Dependencies:** Fedora dist-git availability and pinned rawhide commit.
- **Integration role:** Default RPM-oriented source for these distros; hyperscale is explicitly excluded to allow dedicated override.
- **Risks:**
  - `rawhide` is fast-moving; pinned commit may lag expected spec behavior.
  - Shared config may hide distro-specific differences between CentOS and Fedora.
- **Study notes:** Confirm exact semantics of `Distribution=|...` and profile negation in mkosi matching rules.

## `sources/base-system/systemd/mkosi/mkosi.pkgenv/mkosi.conf.d/debian-ubuntu.conf`

- **Purpose:** Provides Debian-family packaging source selection for Debian and Ubuntu builds.
- **Important symbols/config:**
  - `[Match] Distribution=|debian`, `Distribution=|ubuntu`
  - `[Build] Environment`:
    - `GIT_URL=https://salsa.debian.org/systemd-team/systemd.git`
    - `GIT_SUBDIR=debian`
    - `GIT_BRANCH=debian/master`
    - `GIT_COMMIT=3e1930512d...`
    - `PKG_SUBDIR=debian`
- **Dependencies:** Debian Salsa repo, branch, and subdir layout stability.
- **Integration role:** Directs mkosi to Debian packaging tree, likely reused for Ubuntu-targeted packaging baseline.
- **Risks:**
  - Ubuntu-specific deltas may be absent if relying solely on Debian packaging source.
  - Subdir assumptions (`GIT_SUBDIR=debian`) can break if repo layout changes.
- **Study notes:** Check downstream logic that consumes `GIT_SUBDIR` vs `PKG_SUBDIR` to ensure no path mismatch.

## `sources/base-system/systemd/mkosi/mkosi.pkgenv/mkosi.conf.d/hyperscale.conf`

- **Purpose:** Dedicated source for CentOS Hyperscale profile builds.
- **Important symbols/config:**
  - `[Match] Profiles=hyperscale`
  - `[Assert] Distribution=centos`
  - `[Build] Environment`:
    - `GIT_URL=https://gitlab.com/CentOS/Hyperscale/rpms/systemd.git`
    - `GIT_BRANCH=c10s-sig-hyperscale`
    - `GIT_COMMIT=417b671b17...`
    - `PKG_SUBDIR=hyperscale`
- **Dependencies:** CentOS Hyperscale SIG GitLab repo and branch health.
- **Integration role:** Overrides/default-splits from `centos-fedora.conf` for hyperscale builds; assert guards against accidental use on non-CentOS targets.
- **Risks:**
  - Profile-routing mistakes could bypass this config or cause assertion failures.
  - SIG branch lifecycle changes may invalidate pin.
- **Study notes:** Validate precedence/order behavior between this file and `centos-fedora.conf` in mkosi config merging.

## `sources/base-system/systemd/mkosi/mkosi.pkgenv/mkosi.conf.d/opensuse.conf`

- **Purpose:** Selects openSUSE packaging source for systemd builds.
- **Important symbols/config:**
  - `[Match] Distribution=opensuse`
  - `[Build] Environment`:
    - `GIT_URL=https://github.com/bmwiedemann/openSUSE`
    - `GIT_SUBDIR=packages/s/systemd`
    - `GIT_BRANCH=master`
    - `GIT_COMMIT=7d9cf5c934...`
    - `PKG_SUBDIR=opensuse`
- **Dependencies:** GitHub mirror/repo availability and maintained subdirectory structure.
- **Integration role:** Supplies openSUSE-specific packaging tree and path targeting for mkosi pkgenv.
- **Risks:**
  - Uses a non-official-looking fork/mirror path (`bmwiedemann/openSUSE`), raising provenance/availability concerns.
  - `master` plus pinned commit can drift from current openSUSE packaging practices.
- **Study notes:** Confirm whether this repo is authoritative for the project’s workflow or intentionally a mirror for reproducibility.

