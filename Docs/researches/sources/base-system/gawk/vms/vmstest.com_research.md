# Research: sources/base-system/gawk/vms/vmstest.com

Source group: `group-002193-b37f9ff8864e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/gawk/vms/vmstest.com`

**Purpose**
- OpenVMS DCL test harness for `gawk`, acting as the VMS equivalent of `make check`/test targets.
- Dispatches grouped test suites (`basic`, `unix_tests`, `gawk_ext`, `vms_tests`, `charset_tests`, `machine_tests`, `shlib`, etc.), runs test-specific command lines, and compares outputs to `*.ok`.
- Produces JUnit XML (`test_output.xml`) for automation/CI consumption.

**Important Symbols and Configuration**
- Core command aliases: `echo`, `cmp`, `rm`, `mv`, `sort`, `gawk`.
- Path/logical setup:
- `gawk = "$sys$disk:[-]gawk"` (or `gawk_debug.exe` via `vms_debug`).
- `AWKPATH_srcdir`, `AWKLIBPATH_dir` define logical names for include/extensions.
- Execution controls:
- `list` from `p1..p8`, defaulting to `"all"`; `bigtest` remaps to major suites.
- `list_of_tests` uses a manual depth stack (`listdepth`, `list1`, `list2`, ...) to support recursive group expansion safely.
- JUnit flow:
- `create_junit_test_header`, `junit_report_pass/fail/skip`, `finish_junit_test`.
- Handles VAX vs non-VAX stream LF file creation differences.
- Utility subroutines:
- `exit_code` converts VMS status to Unix-style exit code in output text.
- `define_gawklocale*` sets locale fallbacks (`utf8-50`/`utf8-20`, optional `ja_JP_utf-8`).
- `calc_floatmode` detects floating mode for numeric-format-sensitive tests.
- `fixup_LRL` normalizes record attributes to avoid `DIFF` failures on long records.

**Dependencies**
- Runtime tools: VMS DCL built-ins (`diff`, `sort`, `search`, `convert`, `dump`, `pipe`, `edit/sum`, etc.).
- Built artifacts: parent-dir `gawk` executable, optional extensions (`readfile.exe`, shared-lib tests).
- Environment prerequisites:
- Locale files under `sys$i18n_locale:`.
- Optional GNV coreutils (`gnv$date.exe`) for `strftime`.
- VMS capabilities (PIPE availability, ODS-5 parse mode for some tests).

**Integration Role**
- Bridges Unix-centric upstream gawk tests to VMS semantics with per-test adapters:
- redirects/input behavior differences,
- file version cleanup (`;2`/extra generations),
- unsupported-feature skips,
- output normalization (case/messages/path differences).
- Serves both interactive and automated runs (RSH/SSH), with explicit workarounds for automation-specific artifacts.

**Risks / Fragility**
- Highly environment-dependent: locale packs, pipe support, filesystem format, floating mode, terminal presence.
- Many tests are skipped or “not validated yet”; suite can under-report regressions.
- Significant output post-processing/normalization may hide subtle behavior mismatches.
- Script complexity (many labels/gotos/shared branches) makes maintenance error-prone.
- Historical comments mention known automation anomaly: extra empty output version creation on non-VAX.

**Study Notes**
- Best starting points: `all`, `bigtest`, `list_of_tests`, `common_*` runners, JUnit subroutines.
- To add a test cleanly:
- place it in the correct group list,
- reuse the closest `common_*` path,
- wrap expected-failure exit code tests with `set noOn`/`set On`,
- ensure extra file versions are cleaned before `cmp`,
- emit JUnit pass/fail/skip consistently.
- This file is effectively a compatibility layer encoding VMS-specific behavioral contracts for gawk’s upstream test corpus.

