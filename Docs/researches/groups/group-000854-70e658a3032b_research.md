# Group Research Trace: group-000854-70e658a3032b

## Scope Summary
This group covers the `btrfs-progs` CI orchestration layer in `sources/base-system/btrfs-progs/ci/`: one high-level CI guide (`README.md`), one default local build helper (`build-default`), and eight distro/ABI-specific container build wrappers (`ci-build-*`).

## Cross-File Findings
- The `ci-build-*` scripts share a near-identical template: detect source root, archive a selected branch, append `GITCOMMIT` metadata, gzip tarball, rebuild image, run `test-build` in container.
- Variation is primarily encoded in `CIIMAGEDIR` and configure feature toggles (for example `--disable-zoned`, `--disable-libudev`, `--disable-backtrace`).
- `README.md` defines operational expectations: privileged containers, kernel/device prerequisites, hosted branch strategy, and why docs are disabled in minimal images.
- Common maintainability risk: duplicated wrappers with small deltas and minor hygiene issues (unused `HERE`, commented cleanup).

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/ci/README.md_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/build-default_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/ci-build-almalinux10_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/ci-build-centos8_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/ci-build-leap153_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/ci-build-leap160_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/ci-build-musl_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/ci-build-musl-i386_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/ci-build-rockylinux9_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/ci-build-tumbleweed_research.md`
