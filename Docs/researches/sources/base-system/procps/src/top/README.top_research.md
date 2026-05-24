# Research: sources/base-system/procps/src/top/README.top

Source group: `group-004391-57351a061350`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/procps/src/top/README.top`

- **Purpose**: Historical design/change log (dated March 31, 2011, plus Dec 2011 benchmark addendum) documenting the “new-top” rewrite direction, UX changes, bug handling, and performance claims.
- **Important content/config**:
  - Documents major behavior changes: redesigned field management screen, per-window scrolling/filtering behavior, revised `i` idle toggle semantics, normalized signal handling, thread/task summary wording.
  - Notes compatibility/config shifts: removed `TOPRC` env var support; terminal size env overrides disabled by default unless `TTYGETENVYES`.
- **Dependencies implied**:
  - Relies on `/proc` availability, terminal key capabilities, and rcfile workflow (including symlink-based profile customization).
  - Mentions interaction with `man2html` and manpage macro choices (`.Bd/.Ed`) for documentation fidelity.
- **Integration role**:
  - Acts as maintainer-facing rationale for many compile-time/runtime choices visible in `top.h` and NLS/help text sources.
  - Bridges user-visible behavior, bug tracker history, and performance optimization narratives.
- **Risks / caveats**:
  - Benchmarks are environment-specific (hardware, terminal, workload, options); not a general performance guarantee.
  - Some bug items are explicitly “nearly fixed” or opinionated wish-list closures, so not strict test evidence.
- **Study notes**:
  - Use this as intent/history, not authoritative current behavior.
  - Cross-check each claimed behavior with current `top.c`, `top.h`, and manpage for drift since 2011/2011-redux.

---

## `sources/base-system/procps/src/top/top.h`

- **Purpose**: Central contract/config header for `top`: compile-time feature switches, core constants, key enums, rcfile/window data model, display/output macros, and documented internal function taxonomy.
- **Important symbols/configuration**:
  - **Feature toggles**: `ORIG_TOPDEFS`, `USE_X_COLHDR`, threading toggles (`THREADED_*`), UTF-8/NLS/testing/debug defines, behavior tweaks for scrolling/tree/memory graphs.
  - **Timing/constants**: `DEF_DELAY`, `MSG_USLEEP`, buffer sizes (`SCREENMAX`, `COLHDRSIZ`, `ROWMAXSIZ`, etc.), keyboard codes.
  - **Field model**: `enum pflag` (`EU_*`) is the canonical field index space; must stay synced with field tables.
  - **Window/config model**: `RCW_t`, `RCF_t`, `WIN_t`; persistent flags (`View_*`, `Show_*`, `Qsrt_*`), defaults (`DEF_*`, `*_FIELDS`, `DEF_RCFILE`).
  - **Hot-path macros**: `PUFF`/`PUTT`/`POOF` for terminal output and pseudo-screen diffing; many helper macros (`CHKw`, `FLD*`, `VAR*`).
- **Dependencies**:
  - Depends on terminfo/terminal output (`putp`), procps data stacks (`pids_stack`, stat structs), color constants, rcfile format/versioning.
  - Coupled to NLS tables via shared field enums and text usage.
- **Integration role**:
  - Defines interfaces and invariants consumed across startup, input handling, rendering, sorting, filtering, persistence, and optional threaded refresh paths.
  - Serves as compatibility boundary through `RCF_VERSION_ID` and transformed field encoding (`FLD_OFFSET`/`DEF_FIELDS`).
- **Risks / caveats**:
  - Heavy macro use can hide side effects and complicate debugging/perf analysis.
  - Tight coupling between enums/tables/serialized rcfile layout: easy to break backward compatibility.
  - Large compile-time matrix increases untested combinations and documentation skew (warnings already acknowledge this).
- **Study notes**:
  - Start by mapping `enum pflag` ↔ field table definitions and rcfile encoding flow.
  - Track which toggles are production vs debug-only before modifying behavior.

---

## `sources/base-system/procps/src/top/top_nls.c`

- **Purpose**: Builds and initializes localized string tables for `top`, front-loading gettext resolution into four indexed arrays (`Head`, `Desc`, `Norm`, `Uniq`) to reduce runtime lookup overhead and control translation catalog ordering.
- **Important symbols/configuration**:
  - Table builders: `build_two_nlstabs()`, `build_norm_nlstab()`, `build_uniq_nlstab()`.
  - Initialization entrypoint: `initialize_nls()`, with optional strict completeness checks under `NLS_VALIDATE`.
  - Uses `_()` gettext macro, `setlocale`, `bindtextdomain`, `textdomain`.
  - Translation constraints are embedded as comments: max header widths, 20-char desc limits, special `~N` escape tokens, no trailing newline on specific interactive prompts.
- **Dependencies**:
  - Includes `nls.h`, `top.h`, `top_nls.h`; relies on `EU_MAXPFLGS`, `norm_MAX`, `uniq_MAX` enums for index validity.
  - Runtime depends on locale environment (`LANGUAGE`, `LC_ALL`) and installed `.mo` catalogs.
- **Integration role**:
  - Provides nearly all user-facing text for CLI help, prompts, errors, field labels/descriptions, summary lines, and specialized/help screens.
  - Directly affects display layout correctness (width/format-sensitive strings).
- **Risks / caveats**:
  - Index-table drift is high risk: enum additions without table updates lead to missing strings (caught only with `NLS_VALIDATE`).
  - Translator mistakes in format specifiers, token markers (`~1..~8`), or line endings can break rendering/interactivity.
  - Long/variable translations can cause truncation or visual corruption in constrained terminal layouts.
- **Study notes**:
  - Treat this as both localization data and UI layout logic.
  - When adding fields/messages: update enums, builder assignments, and validation coverage together.

---

## `sources/base-system/procps/src/top/top_nls.h`

- **Purpose**: Public NLS interface header: exports string tables, access macros, enum indices for `Norm`/`Uniq` tables, and `initialize_nls()` declaration.
- **Important symbols/configuration**:
  - Extern tables: `Head_nlstab`, `Desc_nlstab`, `Norm_nlstab`, `Uniq_nlstab`.
  - Access macros: `N_col`, `N_fld`, `N_txt`, `N_fmt`, `N_unq`.
  - Enum keyspaces: `enum norm_nls` and `enum uniq_nls`, each ending in `*_MAX` sentinels used for sizing/validation.
- **Dependencies**:
  - Enum usage must remain synchronized with assignment order in `top_nls.c`.
  - Field-name/description access depends on `top.h` `pflag` enum values.
- **Integration role**:
  - Decouples calling code from literal strings and gettext calls by exposing stable symbolic indices.
  - Provides compile-time structure for NLS completeness and table-index safety.
- **Risks / caveats**:
  - Reordering enum members is ABI/API-breaking for internal table indexing.
  - Typo-level issues in enum names or missing parallel updates in `top_nls.c` cause silent mismatches unless validated.
- **Study notes**:
  - Treat enum order as protocol, not just identifiers.
  - Any new translatable message should be added via: enum entry → table assignment → optional translator guidance comment.

