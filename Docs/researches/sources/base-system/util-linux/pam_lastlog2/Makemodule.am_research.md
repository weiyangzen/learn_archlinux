# Research: sources/base-system/util-linux/pam_lastlog2/Makemodule.am

Source group: `group-009284-65049a053b55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/pam_lastlog2/COPYING`
- **Purpose**: Declares licensing terms for `pam_lastlog2` under BSD 2-Clause (copyright 2023, Thorsten Kukuk).
- **Important symbols/configuration**: No build/code symbols; legal conditions are the two redistribution clauses plus warranty/liability disclaimer.
- **Dependencies**: Legal dependency for redistribution workflows (source and binary packaging).
- **Integration role**: Must be shipped with distributions (also referenced in build metadata as extra distributed content).
- **Risks**: Packaging/compliance risk if copyright + disclaimer text is omitted in source or binary docs.
- **Study notes**: This is a permissive license; check that downstream package metadata preserves notice text verbatim.

### FILE: `sources/base-system/util-linux/pam_lastlog2/Makemodule.am`
- **Purpose**: Automake module gate for building `pam_lastlog2`.
- **Important symbols/configuration**:
  - `if BUILD_PAM_LASTLOG2` conditional controls inclusion.
  - Includes `man/Makemodule.am` and `src/Makemodule.am`.
  - `EXTRA_DIST += pam_lastlog2/COPYING pam_lastlog2/meson.build`.
- **Dependencies**: Depends on automake variable `BUILD_PAM_LASTLOG2` being set by higher-level configure logic.
- **Integration role**: Connects documentation and source submodules into the Autotools build and ensures license/meson files are included in source tarballs.
- **Risks**: If `BUILD_PAM_LASTLOG2` is misconfigured, module and docs are silently excluded.
- **Study notes**: Confirms dual build-system coexistence (Autotools distributing Meson file too).

### FILE: `sources/base-system/util-linux/pam_lastlog2/meson.build`
- **Purpose**: Meson build definition for compiling/installing the `pam_lastlog2` PAM shared module and its man pages.
- **Important symbols/configuration**:
  - `build_pam_lastlog2` is enabled only if:
    - option `build-pam-lastlog2` is on,
    - `build_liblastlog2` is true,
    - `HAVE_SECURITY_PAM_MODULES_H == 1`.
  - Source list: `src/pam_lastlog2.c`.
  - `pamlibdir` defaults to `${libdir}/security` if option is empty.
  - Version script: `src/pam_lastlog2.sym` passed via linker arg `-Wl,--version-script=...`.
  - `shared_module('pam_lastlog2', ...)` with dependencies `[libpam, lastlog2_dep]`.
  - Install is gated by `build_liblastlog2`; man docs appended via `manadocs += lib_pam_lastlog2_manadocs`.
- **Dependencies**:
  - External library: `pam` (`cc.find_library('pam')`).
  - Internal/shared Meson vars from elsewhere: `build_liblastlog2`, `conf`, `dir_include`, `lastlog2_dep`, `lib_pam_lastlog2_manadocs`, `manadocs`.
- **Integration role**: Produces PAM plugin artifact installed into PAM module directory, integrating `lastlog2` functionality into PAM stack deployments.
- **Risks**:
  - Toolchain compatibility risk: `--version-script` is linker-specific (typically GNU ld/lld behavior assumptions).
  - Feature gating can disable build if PAM headers/library are absent.
  - Install condition tied to `build_liblastlog2` may surprise if module option is enabled but base lib build is off.
- **Study notes**: Verify top-level `meson_options.txt` for `build-pam-lastlog2`/`pamlibdir`; inspect `src/pam_lastlog2.sym` for exported ABI surface.

