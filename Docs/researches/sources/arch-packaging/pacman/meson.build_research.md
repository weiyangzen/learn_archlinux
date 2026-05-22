# Research: sources/arch-packaging/pacman/meson.build

## Purpose
Primary build orchestration for pacman, libalpm, scripts, docs, install layout, and test harness.

## Important Symbols / Config
- Project metadata:
- `project('pacman', version: '7.1.0', meson >= 0.61, c_std=gnu99)`.
- `libalpm_version = '16.0.1'`.
- Core path/config synthesis from Meson options (`PREFIX`, `SYSCONFDIR`, `LOCALSTATEDIR`, `ROOTDIR`, etc.).
- Build requirements and validation:
- Requires Bash `>= 4.4.0`.
- Dependency matrix: `libarchive`, optional `libcurl`, optional `gpgme`, crypto backend (`openssl` or `nettle`), optional `libseccomp`, optional i18n (`intl`).
- Feature probing of headers/functions/types/members; outputs generated `config.h`.
- Conditional doc generation via `asciidoc`/`a2x`.
- Build graph:
- static `libcommon`, object/static `libalpm_a`, shared `libalpm`, executables (`pacman`, `pacman-conf`, `testpkg`, `vercmp`).
- Script wrapper generation and configuration-file templating (`pacman.conf`, `makepkg.conf`, drop-ins).
- Install-time directory creation scripts and data install rules.
- Test setup via environment variables and `subdir('test/...')`.
- Summary blocks report build configuration at configure time.

## Dependencies
- Toolchain: C compiler, Meson/Ninja, shell utilities (`file`, `stat`, `sh`).
- Libraries: archive, crypto, optional network/signature/sandbox libs.
- Source subtree modules (`lib/libalpm`, `src/*`, `scripts`, `doc`, `test/*`).

## Integration Role
Central integration hub coupling compile-time capability detection, feature toggles, packaging paths, artifact generation, and test execution.

## Risks
- Highly conditional build surface can hide edge-case regressions in less-tested dependency combinations.
- Platform-specific shell command assumptions (`stat`/`file` variants) are handled but still fragile across uncommon systems.
- Misconfigured options can produce valid builds with missing runtime capabilities (by design for optional deps).

## Study Notes
- Read with `meson_options.txt` for full option semantics.
- CI matrix in `.gitlab-ci.yml` intentionally exercises many option branches defined here.
