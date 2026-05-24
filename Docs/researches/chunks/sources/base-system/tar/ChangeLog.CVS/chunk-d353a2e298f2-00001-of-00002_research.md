### `sources/base-system/tar/ChangeLog.CVS` (chunk 1/2, partial)

- **Purpose**
  - Historical maintenance log for GNU tar’s CVS era (hand-maintained period), covering many changes from ~2009 back into early 2000s in this chunk.
  - Serves as provenance for feature additions, bug fixes, portability work, release/version bumps, and test/doc evolution.

- **Important symbols/configuration surfaced in this chunk**
  - Repeatedly touched entry points: `src/tar.c` (option parsing/CLI semantics), `src/buffer.c` (I/O, volumes, compression), `src/extract.c`, `src/create.c`, `src/list.c`, `src/incremen.c`, `src/xheader.c`, `src/sparse.c`.
  - Option lineage appears heavily here: `--xz`, `--lzma`, `--lzop`, `--auto-compress`, `--no-auto-compress`, `--transform`, `--strip-components`, `--checkpoint-action`, `--exclude-vcs`, `--exclude-tag*`, `--mtime`, `--totals`, `--to-command`, `--occurrence`, `--quoting-style`, etc.
  - Build/config knobs frequently referenced: `configure.ac`, `gnulib.modules`, `bootstrap`, gettext/autotools transitions, version bumps (`1.13.x` through `1.20.x` milestones shown).

- **Dependencies and ecosystem signals**
  - Strong dependency on **gnulib** (frequent module syncs/API adjustments).
  - Ongoing integration with **paxutils** and POSIX/PAX sparse/xheader formats.
  - Test framework migration and expansion (`tests/*.at`, autotest harness updates).
  - Internationalization/toolchain dependencies: gettext, iconv, autoconf/automake.

- **Integration role in the repository**
  - Not executable logic; it is a high-value map for code archaeology.
  - Connects behavior to specific source files and dates, useful for tracing why CLI semantics or archive-format handling behave as they do.
  - Complements modern Git-generated changelog by preserving pre-Git rationale.

- **Risks / caveats**
  - This is a **partial chunk** and ends mid-entry; conclusions must be validated against chunk 2 and actual source history.
  - Manual changelog text may contain typos/inconsistencies and non-uniform detail levels.
  - It describes intent at commit time, not guaranteed current behavior.

- **Study notes**
  - Use this file to locate introduction/regression windows for options/features, then verify in corresponding source/test files.
  - For investigations, anchor on date + file path pairs from entries, then cross-check with current code and tests.
  - Treat this as historical context, not authoritative API/spec documentation.
