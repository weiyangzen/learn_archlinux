# Research: sources/desktop/qtbase/coin/instructions/debian/debian_build_module.yaml

Source group: `group-013369-2494f3851a61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/coin/instructions/debian/debian_build_module.yaml`

**Purpose**
- Defines a CI/COIN Debian packaging + build pipeline for a Qt module, gated by `features` containing `DebianPackaging`.
- Automates cloning packaging repos, generating Debian metadata, building source package, running `sbuild`, and uploading artifacts.

**Important symbols / configuration**
- `enable_if` on property `features: DebianPackaging`.
- Includes `prepare_debian_env.yaml` first, so defaults/env parsing happen before build steps.
- Key env/template variables:
  - `TESTED_MODULE_PLAIN_COIN`, `QT_REPO_MODULE_VERSION`, `MODULE_SOURCES_RELATIVE_STORAGE_PATH`
  - `DEBIAN_RULES_REF` (optional checkout override)
  - `COIN_TARGET_DIST`, `COIN_SBUILD_CHROOT`, `COIN_EXTRA_DEBIAN_REPO`, `COIN_EXTRA_DEBIAN_PACKAGES`
  - `COIN_SKIP_DEBIAN` with sentinel value `MISSING_DEBIAN_INST` to disable most Debian steps.
- Sets `GIT_SSH_COMMAND="ssh -o StrictHostKeyChecking=no"` to avoid host key prompt in CI.
- Fixed packaging generation command uses `--deb-rev 1 --release tqtc-focal`.

**Dependencies**
- External repos:
  - `git@git.qt.io:tqtc-debian/package_generator.git`
  - `git@git.qt.io:tqtc-debian/qt6-<module>.git` (branch `6.6`)
- Tools/binaries: `git`, `wget`, `dpkg-source`, `sbuild`.
- Requires downloaded source tarball from `{{.CoinDownloadURL}}/...`.
- Relies on directory conventions (`output/debian_packages`, `debian_packages`, working dir layout).

**Integration role**
- Acts as module-level Debian build executor in the broader COIN instruction graph.
- Converts module source tarball + packaging repo into `.dsc` and binary packages via `sbuild`.
- Publishes outputs through `UploadArtifact` (`UploadModuleBuildArtifact`).

**Risks / fragility**
- Hardcoded branch (`6.6`) and release (`tqtc-focal`) can drift from module/version policy.
- `StrictHostKeyChecking=no` reduces SSH trust guarantees.
- Heavy reliance on runtime env correctness; missing/misaligned vars can cause late failures.
- Timeout values are large but still fixed; slow infra/network may exceed limits.
- `COIN_SKIP_DEBIAN` silently bypasses core work, which may hide missing coverage if not monitored.

**Study notes**
- Trace where `debian_packages/` gets populated (passed as `--extra-package`) to confirm dependency injection flow.
- Verify naming contract around `sources_unix.tar.gz` and expected orig tarball naming.
- Check whether `DEBIAN_RULES_REF` is commonly set by upstream jobs and how fallback behavior is audited.

---

### FILE: `sources/desktop/qtbase/coin/instructions/debian/prepare_debian_env.yaml`

**Purpose**
- Prepares Debian build environment defaults and module version metadata for downstream packaging/build instructions.
- Also provides module-level skip control for Debian jobs.

**Important symbols / configuration**
- Same feature gate: `features` contains `DebianPackaging`.
- Defaulting logic:
  - `COIN_TARGET_DIST` defaults to `tqtc-focal` if unset.
  - `COIN_SBUILD_CHROOT` defaults by architecture:
    - `stable-arm64-sbuild` for `AARCH64`
    - `stable-amd64-sbuild` for `X86_64`
  - `COIN_SBUILD_DISTRO` set to `arm64-focal` or `amd64-focal` by arch.
- Skip mechanism:
  - Sets `COIN_SKIP_DEBIAN=MISSING_DEBIAN_INST` when `COIN_SKIP_DEBIAN_MODULES` contains current module (`TESTED_MODULE_COIN`).
- Version parsing from `{{.SourceDir}}/.cmake.conf` (except `qt5`):
  - `QT_REPO_MODULE_VERSION`
  - `QT_REPO_MODULE_PRERELEASE_VERSION_SEGMENT`

**Dependencies**
- Depends on COIN runtime/property condition system (`runtime env_var`, `property target.arch`, etc.).
- Depends on `.cmake.conf` format stability and presence of exact regex-matching lines.
- Inputs from higher-level job env: `TESTED_MODULE_COIN`, `COIN_SKIP_DEBIAN_MODULES`, `SourceDir`, target architecture property.

**Integration role**
- Foundational pre-step included by `debian_build_module.yaml`.
- Normalizes distro/chroot/version env so downstream commands can be template-rendered consistently.
- Controls whether downstream Debian instructions execute or are disabled.

**Risks / fragility**
- Regex parsing is format-sensitive; small `.cmake.conf` syntax changes can break env extraction.
- Architecture handling appears explicit for `AARCH64` and `X86_64`; other arches may lack safe defaults.
- Skip logic uses substring-like `contains_value`; delimiter/format of `COIN_SKIP_DEBIAN_MODULES` must be consistent to avoid accidental matches.
- `COIN_SBUILD_DISTRO` is set but not visibly consumed in the paired file; possible dead config or external dependency.

**Study notes**
- Confirm actual consumers of `COIN_SBUILD_DISTRO` across COIN instructions.
- Validate whether `qt5` exclusion is still necessary and documented in modern branches.
- Review how module list matching is implemented for `contains_value` (exact token vs substring).

