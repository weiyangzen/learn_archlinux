# Research: sources/input/libxkbcommon/.github/workflows/github-release.yml

Source group: `group-022717-6d3f916223b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libxkbcommon/.github/workflows/github-release.yml`
- **Purpose:** Auto-creates a GitHub Release whenever a tag matching `xkbcommon-*` is pushed.
- **Important symbols/configuration:** Trigger is `on.push.tags`; workflow-level `permissions: {}` with job-level `contents: write`; `actions/create-release@v1` uses `tag_name` and `release_name` from `${{ github.ref }}`; release body links to `NEWS.md`.
- **Dependencies:** `actions/checkout@v6`, `actions/create-release@v1`, built-in `secrets.GITHUB_TOKEN`.
- **Integration role:** Publishes release metadata after tagging, complementing build/test workflows by turning version tags into visible releases.
- **Risks:** `actions/create-release@v1` is old and depends on default token permissions behavior; `github.ref` includes full ref path (`refs/tags/...`) which may not match desired human-readable release title in all repos.
- **Study notes:** Check tag naming policy and whether release assets are uploaded elsewhere (this workflow only creates release entry, no binaries).

### `sources/input/libxkbcommon/.github/workflows/linux.yml`
- **Purpose:** Primary Linux CI for build, test, sanitizer/valgrind coverage, parser regeneration checks, docs artifact creation, and Python formatting check.
- **Important symbols/configuration:** Matrix over `compiler: [clang, gcc]` and `sanitizers`; excludes clang+sanitizers; `ubuntu-24.04`; Meson flags via env (`MESON_SANITIZE_FLAGS`, `MESON_PARSER_GENERATION`, `CFLAGS_EXTRA`); explicit locale generation (`fr_FR.UTF-8`, custom `xx_YY.UTF-8`); parser freshness check with `git diff --exit-code`; doxygen version gate (`<=1.9.8`); conditional artifact `doxygen-docs`.
- **Dependencies:** apt packages (`doxygen`, `libxcb-xkb-dev`, `wayland` libs, `bison`, `graphviz`, `libicu-dev`, `libclang-dev`, optional sanitizer libs), pip packages (`meson`, `PyYAML`, `ruff`, `Jinja2`, `clang==18.*`), runtime clone/install of upstream `xkeyboard-config`.
- **Integration role:** Core quality gate; feeds `pages.yml` by uploading `doxygen-docs`; validates generated parser sources and enum export script behavior.
- **Risks:** Mutating system dirs (`/usr/share/X11/xkb`) is brittle; reliance on external git clone of `xkeyboard-config` can fail independently of repo changes; strict doxygen ceiling may break as runner packages evolve; matrix excludes clang+sanitizers so one toolchain/sanitizer combo is untested.
- **Study notes:** Cross-check Meson options with `meson.build`; inspect `scripts/export-enums.py`, parser generation targets, and test suite composition (`python-tests`, `x11`, valgrind setup).

### `sources/input/libxkbcommon/.github/workflows/macos.yml`
- **Purpose:** macOS CI build/test with X11-enabled configuration and reduced feature set.
- **Important symbols/configuration:** Runs on `macos-14`; branch/PR triggers mirror Linux; creates Python venv (PEP 668 workaround); Meson setup disables Wayland and parser auto-generation, enables X11, and passes Homebrew-derived XKB/locale roots; tests run with `--no-suite x11`.
- **Dependencies:** Homebrew packages (`libxml2`, `meson`, `ninja`, `xkeyboard-config`, `xorg-server`), Python packages (`PyYaml`, `Jinja2`), writable `/tmp/.X11-unix`.
- **Integration role:** Validates non-Linux portability and macOS-specific build path assumptions.
- **Risks:** X11 tests currently skipped (`FIXME`), lowering coverage; forced `brew link libxml2 --force` may conflict with environment; no explicit Meson version pin may create drift versus Linux/Windows behavior.
- **Study notes:** Investigate why X11 tests are disabled and whether parser auto-generation can be re-enabled; compare feature toggles against expected macOS support policy.

### `sources/input/libxkbcommon/.github/workflows/pages.yml`
- **Purpose:** Deploys generated doxygen docs to GitHub Pages.
- **Important symbols/configuration:** Triggered on push to `master` and manual dispatch; permissions include `pages: write` and `id-token: write`; concurrency group `pages`; downloads artifact `doxygen-docs` from `linux.yml`; deploys with official Pages actions.
- **Dependencies:** `dawidd6/action-download-artifact@v10`, `actions/configure-pages@v5`, `actions/upload-pages-artifact@v4`, `actions/deploy-pages@v4`; upstream artifact from Linux workflow.
- **Integration role:** Documentation publishing stage; downstream of successful Linux sanitizer+gcc job that uploads HTML docs.
- **Risks:** If Linux artifact naming/conditions change, deployment breaks silently at fetch step; third-party artifact-download action introduces supply-chain/version risk compared to first-party equivalents.
- **Study notes:** Verify artifact retention/window and branch strategy (`master` only); confirm docs path layout expected by Pages (`doxygen/` root).

### `sources/input/libxkbcommon/.github/workflows/windows.yml`
- **Purpose:** Windows CI build/test across MSVC (`cl`) and LLVM (`clang-cl`).
- **Important symbols/configuration:** Matrix `cc: ['cl', 'clang-cl']`; uses `windows-2022`; Meson backend `vs`; disables Wayland/X11/docs/xkbregistry; parser auto-generation toggled by compiler (`false` for `cl`, `true` for `clang-cl`); uses `vcvarsall.bat` before setup/build.
- **Dependencies:** Python 3.12, pip `meson!=1.11.0` and `Jinja2`, Chocolatey `winflexbison3`, Visual Studio toolchain environment.
- **Integration role:** Ensures Windows compile/test viability and parser source workflow across native compilers.
- **Risks:** Hardcoded path to VS Enterprise `vcvarsall.bat` may be fragile if runner images change layout/edition; tests run without explicit locale/env setup compared to Linux; feature disables mean partial functional coverage on Windows.
- **Study notes:** Check which tests execute under reduced feature flags; verify whether disabling `xkbregistry` and docs is policy or technical debt.

