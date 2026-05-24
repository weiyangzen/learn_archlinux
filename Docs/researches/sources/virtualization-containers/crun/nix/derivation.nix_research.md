# Research: sources/virtualization-containers/crun/nix/derivation.nix

Source group: `group-029455-70a602656e40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/crun/nix/derivation.nix`

### Purpose
Nix derivation to build a **fully static `crun` binary** from the repo root, with optional CRIU and systemd support, and platform-sensitive libc handling (musl vs glibc static).

### Important symbols / configuration
- `stdenv.mkDerivation { ... }`: main package definition.
- `name = "crun"` / `src = ./..`: package naming and source root.
- `doCheck = false`: tests disabled.
- `enableParallelBuilding = true`: parallel build support.
- `nativeBuildInputs`: autotools/bootstrap and build tooling (`autoreconfHook`, `pkg-config`, `git`, `python3`, etc.).
- `buildInputs`:
  - musl hosts: `argp-standalone`.
  - non-musl: `glibc`, `glibc.static`.
  - always: `libcap`, `libseccomp`, `libsystemd`, `json_c`.
  - optional: `criu` when `enableCriu`.
- `configureFlags`:
  - always static-oriented: `--enable-static`, `--enable-embedded-blake3`.
  - conditional: `--disable-systemd` when `!enableSystemd`.
- `prePatch` sets static-link environment:
  - `CFLAGS='-static -pthread -DSTATIC'`
  - `LDFLAGS='-s -w -static-libgcc -static'`
  - `CRUN_LDFLAGS='-all-static'`
  - `LIBS='...'` assembled from explicit `.a` archives.
- `buildPhase`:
  - normalizes shebangs.
  - generates `git-version.h` from `.tarball-git-version.h`, git HEAD, or `unknown`.
  - builds `libocispec` first, then `crun`.
- `installPhase`: installs only `crun` binary to `$out/bin/crun`.

### Dependencies
- Core runtime/security: `libcap`, `libseccomp`, `json_c`.
- Init integration: `libsystemd` (configurable behavior via flags; library still present in inputs).
- Checkpoint/restore: optional `criu`.
- libc strategy depends on host platform and static archive availability.

### Integration role
This is the central packaging entry for producing a portable static `crun` artifact in Nix-based workflows (likely used by downstream Nix expressions/overlays and CI packaging).

### Risks
- `doCheck = false` can hide regressions.
- Static-linking is brittle across distros/toolchains; missing `.a` archives will fail builds.
- `buildInputs` always includes `libsystemd` while feature can be disabled; possible unnecessary closure/build coupling.
- Version stamping depends on `.git` presence; non-git source trees can degrade to `"unknown"`.

### Study notes
- Verify consistency between `enableSystemd` flag behavior and unconditional `libsystemd` input.
- Confirm whether `EXTRA_LDFLAGS` is consumed by upstream makefiles (it may be inert if unused).
- Review upstream `crun` build system expectations for static builds and `libocispec` ordering.

---

## `sources/virtualization-containers/crun/nix/static.nix`

### Purpose
Reusable override helper that forces a package toward **static-only build behavior**.

### Important symbols / configuration
- `pkg.overrideAttrs (x: { ... })`: mutates existing derivation attrs.
- `doCheck = false`: disables tests.
- Appends configure flags:
  - `--without-shared`
  - `--disable-shared`
- Static toggles:
  - `dontDisableStatic = true`
  - `enableSharedExecutables = false`
  - `enableStatic = true`

### Dependencies
No direct dependency declarations; it relies on the target package already supporting these flags/attrs and having static-capable dependency graph.

### Integration role
Acts as a generic Nix-level policy wrapper likely applied to `crun` or related packages to enforce static linking conventions consistently.

### Risks
- Assumes autotools-style `--disable-shared` semantics; may not apply cleanly to all packages.
- Disabling checks globally can reduce confidence in static variants.
- For packages with mixed build systems, some attrs may be ignored, creating false assurance.

### Study notes
- Confirm where this override is applied in the repo and whether each target derivation honors these attrs.
- Compare with `derivation.nix` static handling to avoid redundant/conflicting settings.

