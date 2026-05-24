# Research: sources/gaming/wine/tools/gitlab/build-linux-arm64

Source group: `group-020489-e35980590b6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/tools/gitlab/build-linux`
- **Purpose:** Per-commit Linux CI build script used during `git rebase --exec` to validate each MR commit for both 64-bit and 32-bit Wine builds.
- **Important symbols/configuration:** `set -Eeuxo pipefail`; generator steps `./tools/make_requests`, `make_specfiles`, `make_makefiles`; dual configure invocations (`--enable-win64` for `build64`, `--enable-werror --with-mingw` for both); conditional install gated by absence of `.git/rebase-merge/git-rebase-todo`; installs to `DESTDIR=$BASEDIR`.
- **Dependencies:** Autotools (`autoreconf`, `configure`), GNU `make`, mingw toolchains, pre-created `build32/` and `build64/`, git metadata and rebase state.
- **Integration role:** Core Linux build executor called from `build.yml` MR and daily jobs; emits install artifacts consumed by later `build-winetest`/test stages.
- **Risks:** `git reset --hard` will discard any generated or accidental local edits; reliance on rebase internals path is brittle; `--enable-werror` can make CI sensitive to compiler warning churn.
- **Study notes:** The `git-rebase-todo` check avoids repeated `install-*` on intermediate rebased commits, reducing artifact noise/time.

### `sources/gaming/wine/tools/gitlab/build-linux-arm64`
- **Purpose:** ARM64-host Linux build path, mainly cross-building Wine with llvm-mingw/clang.
- **Important symbols/configuration:** Prepends `/usr/local/llvm-mingw/bin` to `PATH`; same codegen/autoreconf sequence; single `build64` configure with `--enable-archs=i386,x86_64,aarch64,arm64ec,arm --with-mingw=clang CC=clang`; ends with `git reset --hard`.
- **Dependencies:** llvm-mingw bundle in image, clang toolchain, autotools/make, `build64` directory.
- **Integration role:** Invoked by `build-linux-arm64` job in `build.yml` for MR validation on arm64 runners.
- **Risks:** No install step here, so output is compile-validation only; broad `--enable-archs` matrix may increase failure surface and runtime; hard reset has same data-loss caveat.
- **Study notes:** This script validates multi-arch target support from one arm64 host rather than producing packaged artifacts.

### `sources/gaming/wine/tools/gitlab/build-mac`
- **Purpose:** macOS CI build script supporting both Intel and Apple Silicon runners.
- **Important symbols/configuration:** Detects host via `arch`; on ARM uses Rosetta command prefix `arch -x86_64` and explicit `SDKROOT`; composes Homebrew-based `PATH`/`LIBRARY_PATH`; fronts x86 ccache wrappers; configures `build64` with `--enable-win64 --with-mingw` and Homebrew bison path; conditional install using rebase-todo test; `sleep 2` after reset.
- **Dependencies:** Xcode SDK, Rosetta (ARM path), Homebrew packages (bison/ccache/mingw deps), make/autotools, git rebase state.
- **Integration role:** Executed by mac build jobs in MR and daily pipelines; can publish `usr/local` artifacts (daily) or logs on failure (MR path).
- **Risks:** Rosetta/x86 dependency chain on ARM runners can be fragile; hardcoded Homebrew paths assume runner provisioning; only `build64` path (no parallel 32-bit build directory use).
- **Study notes:** The script is intentionally dual-environment and forces deterministic SDK selection to avoid xcode-select/CLT drift on ARM runners.

### `sources/gaming/wine/tools/gitlab/build.yml`
- **Purpose:** Main build pipeline definition for Wine CI (MR builds, daily builds, SAST, artifact shaping, downstream trigger).
- **Important symbols/configuration:** Hidden template `.wine-build` centralizes image, cache, setup; `GIT_DEPTH: 0` + `git fetch --tags`; `git rebase $CI_MERGE_REQUEST_DIFF_BASE_SHA --exec ...` for per-commit build validation; artifact extraction to `usr/local`; `build-winetest` repackages winetest binaries/args; `build-sast` emits `gl-code-quality-report.json` with custom `SASTFLAGS`; `winehq-bot` posts trigger to project `6`.
- **Dependencies:** GitLab CI features (`extends`, `rules`, `needs`, artifacts/reports), Docker image from `image.docker`, runner tags (`build`, `arm64-build`, `mac`), curl+jq.
- **Integration role:** Orchestrates all compile-oriented stages and hands test binaries to `test.yml` workflows; bridges MR and scheduled/default-branch trigger flows.
- **Risks:** Rebase-exec model can be expensive on long MR histories; depends on internal `.git/rebase-merge` cleanup and script behavior; runner-tag availability is critical; winetest args generation via `sed`/path heuristics may miss edge cases.
- **Study notes:** Key architectural idea is “validate every MR commit,” not just tip commit; this improves bisectability and history hygiene.

### `sources/gaming/wine/tools/gitlab/image.docker`
- **Purpose:** Defines Debian Trixie build image used by Wine Linux CI jobs.
- **Important symbols/configuration:** Aggressive size trimming (`path-exclude`, no recommends); broad package install set for multimedia/graphics/network/input and X stack; architecture split via `case "$ARCH"`:
  - `amd64`: enables `i386` multiarch, installs cross/multilib toolchains and i386 dev libs, manual extraction workaround for some gstreamer i386 dev packages, installs `sarif-converter`.
  - `arm64`: downloads pinned `llvm-mingw` release `20260505`.
  - Common: fetches OSS `soundcard.h`, creates non-root `gitlab` user.
- **Dependencies:** Debian repos, external downloads (GitLab release binary, GitHub llvm-mingw tarball, Debian salsa header), network access during build.
- **Integration role:** Base runtime for `.wine-build` and `.wine-test` jobs; provides compilers, SDK headers/libs, runtime services required by build and test scripts.
- **Risks:** External URL dependencies can break reproducibility/supply chain; manual i386 gstreamer copy is maintenance-sensitive; large dependency surface increases update churn and CVE footprint.
- **Study notes:** The image is explicitly cross-arch and CI-optimized, prioritizing compatibility breadth over minimal package count.

### `sources/gaming/wine/tools/gitlab/image.yml`
- **Purpose:** CI pipeline for building/publishing the multi-arch Wine CI container image.
- **Important symbols/configuration:** Template `.build-image` with `buildah`; push-only-on-default-branch changes to image files; per-arch jobs set `ARCH`; build command passes `--platform=linux/$ARCH` and `--env "ARCH=$ARCH"`; final `build-image` creates/pushes manifest list combining amd64+arm64 tags.
- **Dependencies:** Buildah runner, registry credentials (`CI_REGISTRY_*`, dependency proxy creds), `image.docker`.
- **Integration role:** Produces the `debian-trixie` image consumed by `build.yml` and `test.yml`; keeps CI runtime environment versioned in-repo.
- **Risks:** Manifest assembly depends on successful prior pushes and registry consistency; no explicit signing/attestation in shown config; path-based trigger may miss dependency changes outside listed files.
- **Study notes:** Separation of arch-specific builds then manifest publish is standard for reproducible multi-platform CI images.

### `sources/gaming/wine/tools/gitlab/release.yml`
- **Purpose:** Tag-driven release metadata and GitLab Release creation.
- **Important symbols/configuration:** `release-vars` parses `CI_COMMIT_TAG` expected as `wine-*`, computes `major` and minor bucket (`.0` kept, others mapped to `.x`), emits dotenv `vars.env` with `RELEASE_VERSION`, `RELEASE_URL`, `RELEASE_PATH`; `create-release` consumes dotenv and publishes release with `ANNOUNCE.md` description and source link.
- **Dependencies:** GitLab release CLI image (`registry.gitlab.com/gitlab-org/cli:latest`), tag naming convention, Wine source hosting URL layout.
- **Integration role:** Deploy-stage automation linking Git tag to downloadable source tarball path and GitLab release record.
- **Risks:** Tag format mismatch causes hard failure; URL pattern logic is convention-dependent and may drift from actual hosting scheme.
- **Study notes:** The minor-version bucketing (`.x`) encodes Wine’s directory organization policy directly in CI logic.

### `sources/gaming/wine/tools/gitlab/test.yml`
- **Purpose:** Defines Linux and Windows CI test jobs for MR and daily pipelines.
- **Important symbols/configuration:** `.wine-test` sets non-interactive test environment (Xorg dummy device + FVWM, `DISPLAY=:0`, `WINEDEBUG=err-all,fixme-all`, `LP_NUM_THREADS=4`), caches Gecko/Mono installers (`GECKO_VER=2.47.4`, `MONO_VER=11.1.0`), runs `wineboot`; `.wine-test-windows` clears commit/user text vars to avoid UTF-8 decode issues in external Windows agent tooling; MR jobs split Linux 32/64 and Win10 21H2 32/64; daily jobs run broader smoke tests from daily artifacts.
- **Dependencies:** Artifacts from build jobs (`usr/local`, winetest binaries/args), X server and fvwm in image, Wine runtime, network downloads from `dl.winehq.org`, Windows tagged runners for native winetest execution.
- **Integration role:** Validation layer after build: Linux-side direct test runs and Windows-side targeted regression runs using generated `winetest.args`.
- **Risks:** External downloads can introduce flaky tests; GUI stack bootstrap (`startx`/fvwm) is fragile in CI; selective MR Windows test list depends on earlier args-generation heuristic; hiding debug output (`err-all,fixme-all`) may reduce diagnostics for intermittent failures.
- **Study notes:** Pipeline balances cost by running full Linux suites plus Windows targeted deltas on MRs, then broader recurring checks on default-branch triggers.

