# Research: sources/virtualization-containers/skopeo/rpm/skopeo.spec

Source group: `group-037224-93fe62a6cffa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/rpm/skopeo.spec`

**Purpose**
- RPM spec for building and packaging `skopeo` (plus a `tests` subpackage) across Fedora/RHEL variants.
- Encodes distro-specific feature toggles (btrfs, FIPS, sequoia) and release/version automation flow (Packit + `%autorelease`/`%autochangelog`).

**Important symbols / configuration**
- `%global with_debug 1`: enables debug path; otherwise disables debug package.
- Distro conditionals:
- `%{defined fedora}` sets `build_with_btrfs=1`, `conditional_epoch=1`, and `sequoia=1` for Fedora `>= 43`.
- Non-Fedora path sets `conditional_epoch=2` and `fips=1` (RHEL behavior).
- COPR conditional for `rhcontainerbot/podman-next` sets `next_build=1` and forces `Epoch: 102`; otherwise epoch is `%{conditional_epoch}`.
- `Version: 0` is intentionally placeholder; comments state Packit/upstream automation fills real version.
- Build flags/tag logic:
- Builds Go binary via `%gobuild -o bin/%{name} ./cmd/%{name}`.
- Uses dynamic `BUILDTAGS` from helper scripts (`hack/libsubid_tag.sh`, `hack/btrfs_installed_tag.sh`) plus optional `libtrust_openssl` (FIPS) and `containers_image_sequoia`.
- Explicitly strips specific `CFLAGS` fragments and unsets `LDFLAGS`.
- `%prep` patches Makefile install targets to avoid rebuild during `%install`.

**Dependencies**
- Build-time: Go toolchain/macros, `go-md2man`, `git-core`, crypto/libs (`gpgme-devel`, `libassuan-devel`, `glib2-devel`), `sqlite-devel`, `shadow-utils-subid-devel`, optional `btrfs-progs-devel`.
- Runtime: `containers-common >= 4:1-21`; Fedora 43+ also `podman-sequoia`.
- `tests` subpackage deps: `gnupg`, `jq`, `golang`, `podman`, `crun`, `httpd-tools`, `openssl`, `squashfs-tools`, with `bats`/`fakeroot` as `Recommends`.

**Integration role**
- Acts as packaging bridge from upstream `containers/skopeo` source tarball to distro RPM artifacts.
- Aligns repository with Red Hat/Fedora build ecosystem conventions (`go-rpm-macros`, distro conditionals, COPR behavior).
- Provides optional test-dependency package for system/integration test environments without shipping extra files.

**Risks / maintenance concerns**
- `%prep` `sed` rewrites of Makefile targets are brittle if upstream target names/layout change.
- Manually removing hardening-related flags from `CGO_CFLAGS` may diverge from distro security expectations.
- Empty `%check` means no package-time verification.
- Epoch branching (`1/2/102`) can complicate upgrade/downgrade behavior if policy changes.
- Feature matrix drift risk across Fedora/RHEL due to conditional tags (`sequoia`, `fips`, `btrfs`).

**Study notes**
- Confirm helper scripts in `hack/` remain stable and available at build time.
- Track upstream spec changes at the canonical source URL noted in comments.
- Validate rationale for stripped `CFLAGS` and unset `LDFLAGS` against current toolchain behavior.
- If packaging quality is a focus, inspect external CI/Koji logs since `%check` is intentionally no-op.

