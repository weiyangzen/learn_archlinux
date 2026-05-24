# Research: sources/base-system/util-linux/tests/expected/hardlink/options-maximum-size-8192

Source group: `group-009330-b95a2ecde59d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/hardlink/options-content`
- **Purpose:** Golden output for `hardlink` behavior when using content-only matching semantics.
- **Important symbols/config:** 5 tab-separated columns: `path`, resulting `nlink`, `size`, `mtime`, `mode`; here `mtime` is masked as `1540236xxx` and mode as `perm` to avoid brittle assertions.
- **Observed behavior:** Link counts jump to `10`/`6` groups, indicating aggressive deduplication by content across files that normally differ by metadata.
- **Dependencies:** Depends on the fixed 26-file fixture tree and stable parser of TSV output.
- **Integration role:** Verifies option-specific matching logic and normalization/masking support in the test harness.
- **Risks/study notes:** Placeholder masking can hide regressions in timestamp/permission handling; useful to compare against `options-orig` and `options-dryrun` to isolate metadata effects.

### `sources/base-system/util-linux/tests/expected/hardlink/options-dryrun`
- **Purpose:** Expected output for `--dry-run` (no filesystem mutation).
- **Important symbols/config:** Same 5-column file-state table with real mtimes and modes (`644`, `640`, `600`).
- **Observed behavior:** Every file remains `nlink=1`, confirming no links created.
- **Dependencies:** Requires deterministic fixture metadata (sizes, mtimes, modes).
- **Integration role:** Safety guard that planning/reporting mode does not alter link counts.
- **Risks/study notes:** Timestamp exactness can be platform-sensitive if fixture creation changes.

### `sources/base-system/util-linux/tests/expected/hardlink/options-maximum-size-8191`
- **Purpose:** Validates upper-size filter just below fixture size.
- **Important symbols/config:** Header summary plus table; `Maximum-size=8191` implied by filename, fixture files are `8192` bytes.
- **Observed behavior:** `Linked: 0 files`, all `nlink=1`.
- **Dependencies:** Depends on size gate logic and summary formatting (`Number of test files`, `Linked`, `Saved`).
- **Integration role:** Boundary test for strict size exclusion.
- **Risks/study notes:** Off-by-one bugs would flip this case; summary fields marked `[Redacted]` avoid unstable values.

### `sources/base-system/util-linux/tests/expected/hardlink/options-maximum-size-8192`
- **Purpose:** Validates inclusive boundary when max size equals fixture size.
- **Important symbols/config:** Same summary header style as prior file.
- **Observed behavior:** `Linked: 18 files`, `Saved: 144 KiB`; table shows grouped link counts (`5/4/3/2`), proving dedup happened.
- **Dependencies:** Same fixture and size filter implementation.
- **Integration role:** Paired with `8191` case to confirm threshold semantics.
- **Risks/study notes:** Any change in dedup strategy or candidate grouping changes link-count distribution and expected savings.

### `sources/base-system/util-linux/tests/expected/hardlink/options-nargs`
- **Purpose:** Expected output for argument-count/scope-related option behavior (`nargs` scenario).
- **Important symbols/config:** Same file-state table; no summary header.
- **Observed behavior:** Partial dedup only (`nlink=4` for several clusters, many files left `1`), indicating constrained candidate set versus full-tree linking.
- **Dependencies:** Depends on command-line argument handling and traversal scope.
- **Integration role:** Confirms option parsing affects which files participate in dedup.
- **Risks/study notes:** Meaning is less self-describing than size/dry-run tests; keep paired with test script to avoid misreading intent.

### `sources/base-system/util-linux/tests/expected/hardlink/options-noregex`
- **Purpose:** Golden stderr message when regex-exclude support is unavailable.
- **Important symbols/config:** Exact string: `option --exclude not supported (built without pcre2)`.
- **Dependencies:** Build-time PCRE2 feature flag.
- **Integration role:** Ensures graceful, explicit failure path for unsupported option.
- **Risks/study notes:** Message-text assertions are fragile to wording changes/localization.

### `sources/base-system/util-linux/tests/expected/hardlink/options-orig`
- **Purpose:** Baseline/original file-state snapshot before effective linking options are applied.
- **Important symbols/config:** Same table as dry-run-style output with real mtimes/modes.
- **Observed behavior:** All `nlink=1`.
- **Dependencies:** Stable fixture generation.
- **Integration role:** Reference point for diffing option effects in other expected files.
- **Risks/study notes:** If fixture setup changes, many option tests may fail simultaneously via this baseline drift.

### `sources/base-system/util-linux/tests/expected/hardlink/options-regex-escapes`
- **Purpose:** Validates include/exclude regex handling with escaped/special characters in paths.
- **Important symbols/config:** Contains filename with quotes/symbols (`"§$%&()=?*+`) to exercise escaping.
- **Observed behavior:** Mixed dedup results (`4/3/2/1` link counts), with special-name file staying `1`, consistent with selective regex matching.
- **Dependencies:** Regex engine behavior and escaping rules; likely PCRE2-enabled path.
- **Integration role:** Protects against regressions in pattern parsing and path filtering.
- **Risks/study notes:** Escape semantics can vary across regex backends; keep aligned with build configuration and option parser behavior.

