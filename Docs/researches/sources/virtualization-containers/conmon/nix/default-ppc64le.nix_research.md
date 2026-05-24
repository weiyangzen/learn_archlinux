# Research: sources/virtualization-containers/conmon/nix/default-ppc64le.nix

Source group: `group-028272-b8ff51a6ddbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/conmon/nix/default-amd64.nix`
- **Purpose**: Entry-point Nix expression for amd64/native builds of `conmon`.
- **Important symbols/config**:
  - Imports `./nixpkgs.nix`.
  - Applies `overlays = [ (import ./overlay.nix) ]`.
  - Calls `./derivation.nix` via `.callPackage`.
- **Dependencies**: `nixpkgs.nix`, `overlay.nix`, `derivation.nix`.
- **Integration role**: Thin architecture-specific wrapper selecting package set + overlay, then delegating all build logic.
- **Risks**: No explicit `crossSystem`; behavior depends on evaluator host/target defaults.
- **Study notes**: Functionally mirrors `default.nix`; likely redundant alias for explicit amd64 naming.

### `sources/virtualization-containers/conmon/nix/default-arm64.nix`
- **Purpose**: Cross-build entry-point targeting ARM64.
- **Important symbols/config**:
  - `crossSystem.config = "aarch64-unknown-linux-gnu"`.
  - Same overlay and derivation wiring as other defaults.
- **Dependencies**: Same core trio (`nixpkgs.nix`, `overlay.nix`, `derivation.nix`) plus cross-toolchain support from pinned nixpkgs.
- **Integration role**: Target-selector wrapper for reproducible ARM64 output.
- **Risks**: Cross compilation may fail if upstream deps/tooling are not fully cross-safe.
- **Study notes**: Uses GNU libc target triple (not musl), unlike s390x file.

### `sources/virtualization-containers/conmon/nix/default-ppc64le.nix`
- **Purpose**: Cross-build entry-point for `powerpc64le`.
- **Important symbols/config**:
  - `crossSystem.config = "powerpc64le-unknown-linux-gnu"`.
- **Dependencies**: Same as other arch wrappers.
- **Integration role**: Minimal target specialization; all build behavior remains centralized in `derivation.nix`.
- **Risks**: Architecture-specific static linking quirks may surface in derivation settings.
- **Study notes**: Pattern-identical to arm64/riscv64 wrappers.

### `sources/virtualization-containers/conmon/nix/default-riscv64.nix`
- **Purpose**: Cross-build entry-point for RISC-V 64-bit.
- **Important symbols/config**:
  - `crossSystem.config = "riscv64-unknown-linux-gnu"`.
- **Dependencies**: Shared nixpkgs pin + overlay + common derivation.
- **Integration role**: Enables building from same source/recipe for riscv64 target.
- **Risks**: riscv64 toolchain maturity/perf may affect reliability or build times.
- **Study notes**: Pure wrapper, no target-specific overrides besides triple.

### `sources/virtualization-containers/conmon/nix/default-s390x.nix`
- **Purpose**: Cross-build entry-point for s390x with temporary musl target.
- **Important symbols/config**:
  - `crossSystem.config = "s390x-unknown-linux-musl"`.
  - Inline TODO references nixpkgs issue `#306473` and intent to revert to glibc.
- **Dependencies**: Same base files; temporarily relies on musl cross environment.
- **Integration role**: Exception path for s390x due to known upstream glibc-related issue.
- **Risks**:
  - Behavior divergence from other GNU libc targets.
  - Future switch back to glibc may alter linkage/runtime characteristics.
- **Study notes**: This file captures an active compatibility workaround and should be tracked with upstream issue status.

### `sources/virtualization-containers/conmon/nix/default.nix`
- **Purpose**: Generic/default package entry-point.
- **Important symbols/config**: Same expression shape as `default-amd64.nix` (overlay + callPackage).
- **Dependencies**: `nixpkgs.nix`, `overlay.nix`, `derivation.nix`.
- **Integration role**: Conventional `default.nix` for local `nix-build` / consumers expecting standard default entry.
- **Risks**: Host-dependent targeting if used without explicit cross wrapper.
- **Study notes**: Equivalent to amd64 wrapper in content; naming determines invocation semantics.

### `sources/virtualization-containers/conmon/nix/derivation.nix`
- **Purpose**: Core build recipe for `conmon`, configured for mostly static output.
- **Important symbols/config**:
  - Function args: `{ stdenv, pkgs, enableSystemd ? false }`.
  - `stdenv.mkDerivation rec { name = "conmon"; ... }`.
  - Source filtering: `nix-gitignore.gitignoreSourcePure [ ../.gitignore ] ./..`.
  - `vendorHash = null`, `doCheck = false`, `enableParallelBuilding = true`.
  - `nativeBuildInputs`: `gitMinimal`, `pkg-config` from `buildPackages`.
  - `buildInputs`:
    - Adds `glibc.static` only when host is **not** musl.
    - Always includes `pkgsStatic.glib` and `libseccomp`.
    - `enableSystemd` branch currently has comments only (no direct dependency added).
  - `prePatch` exports static-oriented `CFLAGS`, `LDFLAGS`, `EXTRA_LDFLAGS`; sets `DISABLE_SYSTEMD=1` when `enableSystemd` is false.
  - `buildPhase`: `patchShebangs .` then `make`.
  - `installPhase`: installs `bin/conmon` to `$out/bin/conmon`.
- **Dependencies**: Nixpkgs toolchain/libs; overlay-modified `libseccomp`; source tree Makefile contract.
- **Integration role**: Centralized policy for compilation/linking across all architecture wrappers.
- **Risks**:
  - `doCheck = false` skips validation.
  - Aggressive static flags can break on some targets/toolchains.
  - `enableSystemd` handling is partly implicit/comment-based; easy to misread as fully wired.
  - `vendorHash = null` may be a reproducibility concern if vendoring/fetching is introduced later.
- **Study notes**: Key file for portability/debugging; wrapper files only choose target/platform inputs.

### `sources/virtualization-containers/conmon/nix/nixpkgs.json`
- **Purpose**: Pin metadata for nixpkgs source snapshot.
- **Important symbols/config**:
  - `url`, fixed `rev`, `sha256`/`hash`.
  - Additional provenance fields (`date`, `path`, clone/fetch flags).
- **Dependencies**: Consumed by `nixpkgs.nix`.
- **Integration role**: Reproducibility anchor controlling package-set version.
- **Risks**:
  - Pin age can cause outdated toolchains/security posture.
  - Manual pin updates required to consume upstream fixes (including noted s390x issue resolution).
- **Study notes**: `path` is informational here; fetch path is reconstructed in `nixpkgs.nix` from `url+rev+sha256`.

### `sources/virtualization-containers/conmon/nix/nixpkgs.nix`
- **Purpose**: Imports pinned nixpkgs tarball using data from `nixpkgs.json`.
- **Important symbols/config**:
  - `json = builtins.fromJSON (builtins.readFile ./nixpkgs.json)`.
  - `builtins.fetchTarball` with `url = "${json.url}/archive/${json.rev}.tar.gz"` and `sha256`.
  - Returns `nixpkgs` function/set for callers to parameterize (`overlays`, `crossSystem`, etc.).
- **Dependencies**: Nix builtins + `nixpkgs.json`.
- **Integration role**: Single source of truth for package set import, used by all default entry files.
- **Risks**:
  - Network fetch behavior at evaluation time (unless cached) can affect UX.
  - If JSON/hash drift, evaluations fail hard.
- **Study notes**: Pinning via tarball hash ensures deterministic content.

### `sources/virtualization-containers/conmon/nix/overlay.nix`
- **Purpose**: Local nixpkgs overlay customizing `libseccomp` build behavior.
- **Important symbols/config**:
  - `libseccomp = super.libseccomp.overrideAttrs (...)`.
  - Sets `doCheck = false`.
  - Sets `dontDisableStatic = true` to preserve static build capability.
- **Dependencies**: Upstream `super.libseccomp`.
- **Integration role**: Supports static-linking goals in `derivation.nix` by ensuring suitable `libseccomp` artifact behavior.
- **Risks**:
  - Disabling checks reduces confidence in modified dependency.
  - Overlay affects all package evaluations in this scope; unexpected side effects possible if reused broadly.
- **Study notes**: Overlay intent aligns with derivation’s static flags and `libseccomp` dependency.

