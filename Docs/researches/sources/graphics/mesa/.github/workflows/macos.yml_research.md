# Research: sources/graphics/mesa/.github/workflows/macos.yml

Source group: `group-020551-42f53f7b00c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/.github/workflows/macos.yml`

### Purpose
Defines Mesa’s GitHub Actions macOS CI pipeline (`macOS-CI`) on every `push`, building and testing two GLX variants (`dri`, `xlib`) and uploading logs/install output as artifacts.

### Important symbols and configuration
- `on: push`: runs for all pushes.
- `permissions.contents: read`: least-privilege checkout access.
- Job matrix: `glx_option: ['dri', 'xlib']` creates two CI legs.
- `runs-on: macos-11`: fixed runner image.
- Env:
  - `GALLIUM_DUMP_CPU: true` (debug/perf-related Gallium CPU dump behavior).
  - `MESON_EXEC: /Users/runner/Library/Python/3.11/bin/meson` (pins Meson executable path after user pip install).
- Configure step:
  - Writes `native_config` with `llvm-config = '/usr/local/opt/llvm/bin/llvm-config'`.
  - Meson args include:
    - `-Dmoltenvk-dir=$(brew --prefix molten-vk)`
    - `-Dbuild-tests=true`
    - `-Dgallium-drivers=swrast,zink`
    - `-Dglx=${{ matrix.glx_option }}`

### Dependencies
- GitHub Actions: `actions/checkout@v3`, `actions/upload-artifact@v3`.
- Homebrew packages: `bison`, `expat`, `gettext`, `libx11`, `libxcb`, `libxdamage`, `libxext`, `molten-vk`, `ninja`, `pkg-config`, `python@3.10`.
- Python user packages: `mako`, `meson`.
- Toolchain assumptions: LLVM at `/usr/local/opt/llvm/bin/llvm-config`.

### Integration role
Acts as the macOS validation lane for Mesa with Gallium `swrast,zink` and dual GLX backend coverage, then preserves diagnostics (`build/meson-logs/`) and install tree for post-failure analysis.

### Risks and fragility
- Hardcoded paths (`MESON_EXEC`, `llvm-config`) may break with runner/Homebrew layout changes.
- `macos-11` image lifecycle/deprecation can cause future CI failures.
- Mixed Python versions (`python@3.10` via brew vs Meson path under Python 3.11 user site) can create tool consistency issues.
- Uses `@v3` action pins (stable but not latest major).

### Study notes
- Compare with Linux CI files to see if feature/test coverage differs materially.
- Verify whether `zink + molten-vk` on macOS is intended as a primary regression gate or smoke coverage.
- Check if path hardcoding is duplicated elsewhere; candidate for centralizing via `brew --prefix` discovery.

