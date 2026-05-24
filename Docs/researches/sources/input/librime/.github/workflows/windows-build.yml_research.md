# Research: sources/input/librime/.github/workflows/windows-build.yml

Source group: `group-022689-0136e80b6980`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/librime/.github/workflows/commit-ci.yml`
- **Purpose:** Main CI entrypoint for regular development changes; enforces lint first, then fans out platform builds.
- **Important symbols/config:** `on.push.branches: '**'` with `tags-ignore: '**'` means branch pushes run but tag pushes do not; `pull_request` and `workflow_dispatch` also enabled. `lint` job runs `./action-install-clang-format.sh 18` then `make clang-format-lint`. `linux/macos/windows/docker` jobs all `needs: lint`.
- **Dependencies:** Local reusable workflows (`linux-build.yml`, `macos-build.yml`, `windows-build.yml`, `docker-build.yml`), `actions/checkout@v5`, project `Makefile`, helper install scripts.
- **Integration role:** Acts as orchestrator for quality gate + cross-platform validation, passing plugin list into macOS/Windows builds.
- **Risks:** Broad branch trigger can increase CI load; lint as single gate can block all downstream jobs; plugin set is duplicated here and in release workflow (drift risk).
- **Study notes:** This is a composition workflow; most platform specifics live in called workflows.

## `sources/input/librime/.github/workflows/docker-build.yml`
- **Purpose:** Reusable workflow that verifies Docker image buildability.
- **Important symbols/config:** Triggered only via `workflow_call`; single `build` job on `ubuntu-latest`; executes `docker build -t librime .`.
- **Dependencies:** `actions/checkout@v5`, repository `Dockerfile` and build context.
- **Integration role:** Optional portability/packaging check invoked by `commit-ci.yml`.
- **Risks:** No cache or matrix, so slower cold builds; no runtime test after build, only build success.
- **Study notes:** Minimal smoke-check workflow; useful signal but limited verification depth.

## `sources/input/librime/.github/workflows/linux-build.yml`
- **Purpose:** Reusable Linux compile/test workflow across GCC and Clang.
- **Important symbols/config:** `workflow_call` input `repository`; matrix `{gcc, clang}` with mapped `CXX`; exports `CC/CXX`; runs `./action-install-linux.sh` then `make test` with `CMAKE_GENERATOR=Ninja`.
- **Dependencies:** `actions/checkout@v5`, Linux install script, Ninja-based CMake via Makefile.
- **Integration role:** Shared by both commit CI and release CI for Linux validation.
- **Risks:** Matrix only covers one distro image (`ubuntu-24.04`); no artifact publication from Linux path in release pipeline.
- **Study notes:** Clean reusable unit; repository input suggests it can build forks/alternate repos.

## `sources/input/librime/.github/workflows/macos-build.yml`
- **Purpose:** Reusable macOS build/test workflow with artifact packaging for universal build variant.
- **Important symbols/config:** Matrix on `macos-15-intel` and `macos-15`; only ARM runner path sets `create-distributable: true` and `build_variant: universal`. Env includes `boost_version`, `BOOST_ROOT`, `RIME_PLUGINS`. Uses cache keyed by OS + variant/arch + `submodule-status`. Produces `rime-*.tar.bz2` and `rime-deps-*.tar.bz2`.
- **Dependencies:** `actions/checkout@v5` with recursive submodules, Homebrew (`ninja`), `install-boost.sh`, `make deps/test/install`, `actions/cache@v4`, `actions/upload-artifact@v4`, plugin installer script.
- **Integration role:** Provides macOS verification and release artifacts; consumed by commit and release orchestrators.
- **Risks:** Caching depends on submodule hash only (other dependency drift may miss invalidation); artifact generation limited to one matrix leg; plugin install script behavior is external and critical.
- **Study notes:** Distinguishes CI validation vs distributable creation via matrix flags, which keeps intel run as test-only.

## `sources/input/librime/.github/workflows/release-ci.yml`
- **Purpose:** Release-oriented orchestrator for master nightly and tag-based stable releases.
- **Important symbols/config:** Trigger on `push` to `master` and tags matching `[0-9]+.*`, plus manual dispatch. Calls Linux/macOS/Windows reusable workflows. `release` job needs `[macos, windows]`, downloads merged artifacts, then:
- **Important symbols/config:** Nightly path when repo is `rime/librime` and ref is `refs/heads/master` (`automatic_release_tag: latest`, `prerelease: true`).
- **Important symbols/config:** Stable path otherwise (`draft: true`, prerelease if tag name contains `-`).
- **Dependencies:** `actions/download-artifact@v5`, `marvinpinto/action-automatic-releases@latest`, upstream artifact uploads from platform workflows.
- **Integration role:** Converts platform build outputs into GitHub Releases.
- **Risks:** Linux build is not in `needs` for release publishing, so Linux failures may not block release artifacts; reliance on `@latest` action tag can introduce unpinned behavior changes.
- **Study notes:** Release policy is branch/tag-driven and repository-identity-gated for nightly publishing.

## `sources/input/librime/.github/workflows/windows-build.yml`
- **Purpose:** Reusable Windows workflow covering MSVC/Clang matrix plus separate MinGW (MSYS2) build path, with artifact packaging.
- **Important symbols/config:** `workflow_call` inputs `repository`, `rime_plugins`.  
- **Important symbols/config:** `build` job matrix includes `msvc x64`, `clang x64`, and extra `msvc x86` cross build (`cross_arch: x64_x86`). Creates `env.bat` with `CC/CXX/CMAKE_GENERATOR`. Uses `ilammy/msvc-dev-cmd@v1` for MSVC env, installs Ninja via pip, LLVM via Chocolatey for clang. Caches deps by OS/compiler/arch/submodule hash. Builds/tests via `build.bat`, packages via `7z`, uploads two artifacts.
- **Important symbols/config:** `build-mingw` job uses `msys2/setup-msys2@v2` (`UCRT64`), installs toolchain/libs, configures with CMake+Ninja, test step intentionally disabled due to linked glog issue, packages tarballs, uploads main artifact.
- **Dependencies:** Multiple ecosystem tools (MSVC toolchain, LLVM, Ninja, MSYS2 packages), Boost install script, plugin installers, CMake/ctest/build scripts, artifact/cache actions.
- **Integration role:** Supplies Windows validation and release assets for both commit and release orchestration.
- **Risks:** Complex multi-toolchain setup raises flake probability; mingw tests are disabled (reduced confidence); mixed packaging formats (`.7z` vs `.tar.bz2`) increase downstream handling complexity.
- **Study notes:** This is the most operationally dense workflow; key reliability levers are dependency caching, toolchain provisioning, and script stability.

