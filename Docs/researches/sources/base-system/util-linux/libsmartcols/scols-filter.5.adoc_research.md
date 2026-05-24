# Research: sources/base-system/util-linux/libsmartcols/scols-filter.5.adoc

Source group: `group-009266-a84c3c8d63e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/libsmartcols/COPYING`
- **Purpose**: Declares licensing terms for `libsmartcols` as LGPL-2.1-or-later.
- **Important symbols/config**: No code symbols; key reference is `../Documentation/licenses/COPYING.LGPL-2.1-or-later`.
- **Dependencies**: Legal dependency on the upstream license text file path being present in source distribution.
- **Integration role**: Packaged as extra distribution metadata (see `Makemodule.am`), supports compliance for downstream consumers.
- **Risks**: If referenced license file is missing in downstream packaging, compliance/documentation can be incomplete.
- **Study notes**: Distinguish this library license file from GPL notices in docs/man content.

## `sources/base-system/util-linux/libsmartcols/Makemodule.am`
- **Purpose**: Automake module wiring for building, docs inclusion, pkg-config install data, and manpage distribution for `libsmartcols`.
- **Important symbols/config**:
  - Build gate: `if BUILD_LIBSMARTCOLS`
  - Includes: `libsmartcols/src/Makemodule.am`, `libsmartcols/samples/Makemodule.am`
  - Optional docs gate: `if ENABLE_GTK_DOC` then `SUBDIRS += libsmartcols/docs`
  - Packaging: `pkgconfig_DATA += libsmartcols/smartcols.pc`, `EXTRA_DIST += libsmartcols/COPYING`
  - Manpage distribution: `MANPAGES += .../scols-filter.5`, `dist_noinst_DATA += .../scols-filter.5.adoc`
- **Dependencies**: Autotools conditionals (`BUILD_LIBSMARTCOLS`, `ENABLE_GTK_DOC`) and generated/maintained `smartcols.pc`.
- **Integration role**: Legacy/autotools build path for source inclusion, docs, and install metadata.
- **Risks**: Divergence risk with Meson config if files/flags/manpage handling are changed in one build system only.
- **Study notes**: Track parity with `meson.build` when auditing build regressions.

## `sources/base-system/util-linux/libsmartcols/meson.build`
- **Purpose**: Meson build definition for `libsmartcols`, including parser/scanner generation, library build, symbol versioning, dependency export, pkg-config generation, and man-doc registration.
- **Important symbols/config**:
  - `defs.set('LIBSMARTCOLS_VERSION', pc_version)`
  - Parser/scanner generators:
    - `scols_bison` on `src/filter-parser.y`
    - `scols_flex` on `src/filter-scanner.l`
  - Core source list in `lib_smartcols_sources` (table, print, filter, grouping, etc.).
  - Symbol script: `src/libsmartcols.sym` via linker arg `-Wl,--version-script=...` if supported.
  - Library target: `both_libraries('smartcols', ...)` (shared+static behavior).
  - Internal dependency export: `smartcols_dep = declare_dependency(...)`; optional `meson.override_dependency('smartcols', ...)`.
  - Build/install gates controlled by `build_libsmartcols`.
  - `pkgconfig.generate(... description : 'table or tree library' ...)`
- **Dependencies**:
  - Build tools: `bison`, `flex`, compiler/linker support for version scripts.
  - Internal libs/vars: `list_h`, `dir_include`, `lib_common`, `libsmartcols_version`, `pc_version`.
  - Meson version conditional (`>=0.54.0`) for dependency override.
- **Integration role**: Primary Meson integration point exposing `libsmartcols` to other util-linux components and external consumers via pkg-config and Meson dependency override.
- **Risks**:
  - Parser/scanner generation introduces toolchain dependency fragility.
  - Conditional version-script usage may produce different symbol exports across toolchains.
  - Build flag gating (`build_libsmartcols`) can disable dependency exposure unexpectedly.
- **Study notes**: Compare exported symbols and ABI behavior across environments with/without linker version-script support.

## `sources/base-system/util-linux/libsmartcols/scols-filter.5.adoc`
- **Purpose**: Manpage source documenting filter expression syntax and semantics for `libsmartcols` consumers.
- **Important symbols/config**:
  - Grammar-like syntax for `expr`, `param`, `integer`, `float`, `boolean`, `string`, `holder`.
  - Operators and aliases: logical/comparison plus regex (`=~`, `!~`), and C-style aliases (`&&`, `||`, etc.).
  - Type behavior: holder defaults to string; casting rules; precedence statement.
  - Limitations: non-negative numeric support, `uint64` integer semantics, `long double` float, size suffixes.
  - Includes common man fragments (`bugreports`, `footer-lib`, optional `translation`).
- **Dependencies**:
  - AsciiDoc toolchain and included common adoc fragments.
  - Runtime behavior depends on parser/evaluator implementation in filter-related source files.
- **Integration role**: User/developer-facing contract for CLI/app filter expressions (e.g., `lsblk --filter ...`), aligned with generated parser/scanner and evaluator.
- **Risks**:
  - Doc/implementation drift (grammar precedence wording vs actual parser behavior).
  - Potential ambiguity in regex description wording could cause user confusion if implementation differs.
- **Study notes**: Validate precedence and operand expectations against `filter-parser.y` and filter evaluator code during deep-dive.

## `sources/base-system/util-linux/libsmartcols/smartcols.pc.in`
- **Purpose**: Template for generating `smartcols.pc` pkg-config metadata for downstream compilation/linking.
- **Important symbols/config**:
  - Variables: `prefix`, `exec_prefix`, `libdir`, `includedir`
  - Metadata: `Name: smartcols`, `Description: table or tree library`, `Version: @LIBSMARTCOLS_VERSION@`
  - Consumer flags: `Cflags: -I${includedir}/libsmartcols`, `Libs: -L${libdir} -lsmartcols`
- **Dependencies**:
  - Substitution values from build system (`@...@` tokens).
  - Install layout correctness for include and library dirs.
- **Integration role**: Standard discovery mechanism for external builds (`pkg-config --cflags --libs smartcols`).
- **Risks**:
  - Incorrect substituted dirs/version can break downstream builds or link against wrong ABI.
  - Must stay synchronized with actual install paths and library naming.
- **Study notes**: Cross-check generated `.pc` in both Autotools and Meson flows for parity.

