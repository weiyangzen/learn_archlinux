# Research: sources/base-system/util-linux/tests/expected/findmnt/filterQ-options-nameval-multi

Source group: `group-009325-b95f95acf672`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/findmnt/df-options`
- **Purpose/role:** Sanity-check aliases for df-style views.
- **Key symbols/config:** `-D`, `-I`, `--df`, `--dfi` all expected `OK`.
- **Deps/risks/study:** Depends on option parser only; risk is alias drift when CLI flags change.

### `sources/base-system/util-linux/tests/expected/findmnt/filter-options`
- **Purpose/role:** Baseline positive filter by mount options.
- **Key symbols/config:** Columns `TARGET SOURCE FSTYPE OPTIONS`; full filtered tree; `rc=0`.
- **Deps/risks/study:** Depends on option-token matching and tree rendering; sensitive to option ordering and fixture mount set.

### `sources/base-system/util-linux/tests/expected/findmnt/filter-options-name`
- **Purpose/role:** Filter by option name (no value).
- **Key symbols/config:** Matches autofs mounts with `fd=...`; `rc=0`.
- **Deps/risks/study:** Parser must recognize key presence independent of value.

### `sources/base-system/util-linux/tests/expected/findmnt/filter-options-nameval`
- **Purpose/role:** Filter by specific option key/value.
- **Key symbols/config:** Single hit on `fd=22`; `rc=0`.
- **Deps/risks/study:** Exact value matching path; risk from numeric/string normalization.

### `sources/base-system/util-linux/tests/expected/findmnt/filter-options-nameval-multi`
- **Purpose/role:** Multi-constraint option match.
- **Key symbols/config:** `devpts` row with `gid=5,mode=620,ptmxmode=000`; `rc=0`.
- **Deps/risks/study:** Multi-token AND behavior is implied; verify delimiter handling.

### `sources/base-system/util-linux/tests/expected/findmnt/filter-options-nameval-neg`
- **Purpose/role:** Negative option-name/value filtering.
- **Key symbols/config:** Large tree excluding one matching branch; `rc=0`.
- **Deps/risks/study:** Negation logic correctness is central; easy regression if filter precedence changes.

### `sources/base-system/util-linux/tests/expected/findmnt/filter-options-neg`
- **Purpose/role:** Negative option filter (exclude option set).
- **Key symbols/config:** Keeps only ext3/ext4 roots with `noatime`; `rc=0`.
- **Deps/risks/study:** Tests inverse selection; risk if pseudo/real FS classification leaks in.

### `sources/base-system/util-linux/tests/expected/findmnt/filter-options-no`
- **Purpose/role:** Alias/syntax variant of negative options filter.
- **Key symbols/config:** Same expected rows as `filter-options-neg`; `rc=0`.
- **Deps/risks/study:** Ensures equivalent CLI spellings remain identical.

### `sources/base-system/util-linux/tests/expected/findmnt/filter-options-no-multi`
- **Purpose/role:** Multi-value negative option case.
- **Key symbols/config:** Single `blkio` cgroup row; `rc=0`.
- **Deps/risks/study:** Confirms exclusion combinator behavior on cgroup options.

### `sources/base-system/util-linux/tests/expected/findmnt/filter-types`
- **Purpose/role:** Positive filter by filesystem type.
- **Key symbols/config:** `ext3` entries only (`/`, `/boot`); `rc=0`.
- **Deps/risks/study:** Type parser/token splitter must be stable.

### `sources/base-system/util-linux/tests/expected/findmnt/filter-types-multi`
- **Purpose/role:** Multi-type filter.
- **Key symbols/config:** `ext3` + `ext4` (`/home/kzak`) included; `rc=0`.
- **Deps/risks/study:** Validates list semantics (likely OR over types).

### `sources/base-system/util-linux/tests/expected/findmnt/filter-types-neg`
- **Purpose/role:** Negative filesystem-type filter.
- **Key symbols/config:** Excludes real disk filesystems, keeps pseudo/network mounts; `rc=0`.
- **Deps/risks/study:** Cross-check with pseudo/real test paths; risk from type taxonomy changes.

### `sources/base-system/util-linux/tests/expected/findmnt/filterQ-options`
- **Purpose/role:** `-Q` query grammar variant for options.
- **Key symbols/config:** Output mirrors `filter-options`; `rc=0`.
- **Deps/risks/study:** Ensures query parser and legacy filter path produce same result.

### `sources/base-system/util-linux/tests/expected/findmnt/filterQ-options-name`
- **Purpose/role:** `-Q` option-name query.
- **Key symbols/config:** Same autofs subset as non-`Q`; `rc=0`.
- **Deps/risks/study:** Query AST for “has key” must match classic parser.

### `sources/base-system/util-linux/tests/expected/findmnt/filterQ-options-nameval`
- **Purpose/role:** `-Q` key/value option query.
- **Key symbols/config:** Single `sys/kernel/security` hit; `rc=0`.
- **Deps/risks/study:** Exact-expression evaluation in query engine.

### `sources/base-system/util-linux/tests/expected/findmnt/filterQ-options-nameval-multi`
- **Purpose/role:** `-Q` multi key/value option query.
- **Key symbols/config:** `devpts` row only; `rc=0`.
- **Deps/risks/study:** Validates conjunction handling in query language.

### `sources/base-system/util-linux/tests/expected/findmnt/filterQ-options-nameval-neg`
- **Purpose/role:** `-Q` negated key/value query.
- **Key symbols/config:** Broad tree result; `rc=0`.
- **Deps/risks/study:** Negation precedence in query parser is high-risk.

### `sources/base-system/util-linux/tests/expected/findmnt/filterQ-options-neg`
- **Purpose/role:** `-Q` negative options filtering.
- **Key symbols/config:** Same three real FS rows as non-`Q`; `rc=0`.
- **Deps/risks/study:** Parity test between two filtering frontends.

### `sources/base-system/util-linux/tests/expected/findmnt/filterQ-options-no`
- **Purpose/role:** `-Q` variant for “no option” semantics.
- **Key symbols/config:** Same output as `filterQ-options-neg`; `rc=0`.
- **Deps/risks/study:** Guards synonym compatibility.

### `sources/base-system/util-linux/tests/expected/findmnt/filterQ-options-no-multi`
- **Purpose/role:** `-Q` multi negative options case.
- **Key symbols/config:** `blkio` single-row result; `rc=0`.
- **Deps/risks/study:** Query tokenization of comma-separated options.

### `sources/base-system/util-linux/tests/expected/findmnt/filterQ-types`
- **Purpose/role:** `-Q` type filter.
- **Key symbols/config:** ext3-only (`/`, `/boot`); `rc=0`.
- **Deps/risks/study:** Type predicate in query grammar must align with `-t`.

### `sources/base-system/util-linux/tests/expected/findmnt/filterQ-types-multi`
- **Purpose/role:** `-Q` multi-type filter.
- **Key symbols/config:** ext3 + ext4 rows; `rc=0`.
- **Deps/risks/study:** Multi-value OR behavior consistency.

### `sources/base-system/util-linux/tests/expected/findmnt/filterQ-types-neg`
- **Purpose/role:** `-Q` negated type filter.
- **Key symbols/config:** Pseudo/network-heavy tree; `rc=0`.
- **Deps/risks/study:** Checks negation in type predicate path.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-all`
- **Purpose/role:** Full canonical tree output.
- **Key symbols/config:** Unicode tree glyphs (`├─`, `└─`), all major mounts.
- **Deps/risks/study:** Formatting-sensitive snapshot; brittle to tree-sort/order changes.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-ascii`
- **Purpose/role:** ASCII-only tree rendering.
- **Key symbols/config:** `|-`, `` `- `` structure.
- **Deps/risks/study:** Terminal/locale-safe fallback rendering behavior.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-bytes`
- **Purpose/role:** Placeholder for `--bytes`-related output behavior.
- **Key symbols/config:** Literal `<bytes>` markers only.
- **Deps/risks/study:** Likely sentinel/fixture stub; low semantic coverage by itself.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-canonicalization`
- **Purpose/role:** Path canonicalization expectation.
- **Key symbols/config:** Only `TARGET` header + `/`.
- **Deps/risks/study:** Minimal test; good to pair with symlink/relative-path edge cases.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-default`
- **Purpose/role:** Default output contract for standard invocation.
- **Key symbols/config:** ASCII tree + `rc=0`.
- **Deps/risks/study:** Core regression anchor; very sensitive to mount fixture drift.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-direction-backward`
- **Purpose/role:** Traversal/search direction control (backward).
- **Key symbols/config:** Returns `blkio` branch row only.
- **Deps/risks/study:** Confirms graph-walk direction semantics.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-direction-forward`
- **Purpose/role:** Traversal/search direction control (forward).
- **Key symbols/config:** Returns `systemd` cgroup branch row only.
- **Deps/risks/study:** Complements backward case; detects iterator regressions.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-empty-file`
- **Purpose/role:** Failure mode for empty input source.
- **Key symbols/config:** `rc=1`.
- **Deps/risks/study:** Exit-code contract test; no stdout content expected.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-force-tree`
- **Purpose/role:** Force tree formatting even when not default.
- **Key symbols/config:** Same full tree shape as default; `rc=0`.
- **Deps/risks/study:** Validates output-mode override precedence.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-hyperlink`
- **Purpose/role:** Hyperlink/OSC8 output escape handling.
- **Key symbols/config:** Contains `033]8;;`.
- **Deps/risks/study:** Escape sequence portability and quoting are common breakpoints.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-id`
- **Purpose/role:** Lookup by mount ID or ID-focused query.
- **Key symbols/config:** Single `/proc` row.
- **Deps/risks/study:** Depends on deterministic ID mapping in fixture context.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-invert-pseudo`
- **Purpose/role:** Inverted pseudo-filesystem selection.
- **Key symbols/config:** Keeps real mounts + usbfs + cifs.
- **Deps/risks/study:** `pseudo` classification boundary is subtle (e.g., usbfs treatment).

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-json`
- **Purpose/role:** Structured JSON output contract.
- **Key symbols/config:** `filesystems[]`, nested `children`, escaped CIFS UNC path.
- **Deps/risks/study:** Parser-facing stability test; ordering/escaping changes are high-impact.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-kernel`
- **Purpose/role:** Kernel-source view output.
- **Key symbols/config:** Same broad tree + `rc=0`.
- **Deps/risks/study:** Ensures kernel backend parity with default backend for fixture.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-list`
- **Purpose/role:** Flat list mode (non-tree).
- **Key symbols/config:** Ordered rows without branch glyphs.
- **Deps/risks/study:** Ordering determinism is key for stable diffs.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-list-columns`
- **Purpose/role:** Column metadata/help listing.
- **Key symbols/config:** Names/types/descriptions (`TARGET`, `UNIQ-ID`, `VFS-OPTIONS`, etc.).
- **Deps/risks/study:** CLI documentation contract; affected by new/renamed columns.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-messy-mountinfo`
- **Purpose/role:** Robustness against irregular/complex mountinfo.
- **Key symbols/config:** FSROOT-style `source[/subpath]`, deleted paths, mixed RO/RW, `rc=0`.
- **Deps/risks/study:** High-value parser stress test; edge-case escaping and nesting risk.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-nofsroot`
- **Purpose/role:** Output when FSROOT details are suppressed/normalized.
- **Key symbols/config:** Same topology as messy case, but simplified `SOURCE`.
- **Deps/risks/study:** Verifies source canonicalization toggle behavior.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-pairs`
- **Purpose/role:** Key/value “pairs” machine-readable format.
- **Key symbols/config:** `KEY="value"` rows; CIFS backslashes escaped as `\x5c`.
- **Deps/risks/study:** Critical for shell parsing; escaping rules are regression-prone.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-pseudo`
- **Purpose/role:** Pseudo-filesystem-only selection.
- **Key symbols/config:** Includes proc/sys/dev and related pseudo mounts, excludes real root/boot/home.
- **Deps/risks/study:** Depends on internal pseudo-FS classification list.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-raw`
- **Purpose/role:** Unformatted raw table mode.
- **Key symbols/config:** Space-separated rows, no tree chars, escaped CIFS backslashes.
- **Deps/risks/study:** Machine-ingest format; spacing/token boundaries must remain predictable.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-real`
- **Purpose/role:** Real-filesystem-only selection.
- **Key symbols/config:** `/`, `/boot`, `/home/kzak`, `/mnt/sounds`, plus `/proc/bus/usb`.
- **Deps/risks/study:** Boundary between “real” and special filesystems is nuanced.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-submounts`
- **Purpose/role:** Submount-focused query under `/sys`.
- **Key symbols/config:** Starts at `/sys` with cgroup/security/debug descendants; `rc=0`.
- **Deps/risks/study:** Tree slicing correctness for subtree extraction.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-verify`
- **Purpose/role:** Verification/report mode output.
- **Key symbols/config:** Checklist entries with `[ ]` and `[W]` warnings (passno/type/block-device).
- **Deps/risks/study:** Diagnostic text is user-facing contract; warning wording can break tests.

### `sources/base-system/util-linux/tests/expected/findmnt/outputs-verify.err`
- **Purpose/role:** stderr summary for verify run.
- **Key symbols/config:** `0 parse errors, 0 errors, 3 warnings`.
- **Deps/risks/study:** Confirms warning counts and stream separation (stdout vs stderr).

### `sources/base-system/util-linux/tests/expected/findmnt/target-non-root`
- **Purpose/role:** Negative target lookup case.
- **Key symbols/config:** `rc=1`.
- **Deps/risks/study:** Exit status behavior when target not found.

### `sources/base-system/util-linux/tests/expected/findmnt/target-root`
- **Purpose/role:** Positive target lookup for `/`.
- **Key symbols/config:** Single root row + `rc=0`.
- **Deps/risks/study:** Baseline correctness for direct target match.

