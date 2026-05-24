# Research: sources/base-system/nftables/tests/shell/testcases/optionals/update_object_handles_0

Source group: `group-004236-47993e8c9081`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `comments_0`
- **Purpose:** Verifies rule comments are accepted and rendered in `list table` output.
- **Important symbols/config:** Uses `$NFT` test harness variable; rule includes `comment test_comment`; queries with `-a` (show handles/extra annotations).
- **Dependencies:** `nft` CLI behavior, shell `grep`.
- **Integration role:** Guards parser+printer path for per-rule comments in optional-feature test suite.
- **Risks:** Output-format coupling (`accept comment \"test_comment\"`) can break on harmless formatting changes.
- **Study notes:** Good minimal smoke test for comment round-trip visibility.

### `comments_chain_0`
- **Purpose:** Confirms chain-level comments parse from ruleset input.
- **Important symbols/config:** `# NFT_TEST_REQUIRES(NFT_TEST_HAVE_comment)` gate; `EXPECTED` heredoc-like string fed via `$NFT -f -`.
- **Dependencies:** Feature flag `NFT_TEST_HAVE_comment`; stdin ruleset parsing.
- **Integration role:** Validates comment support beyond rules (chain object metadata).
- **Risks:** No explicit post-assertion beyond successful parse/load; failure detection relies on `set -e`.
- **Study notes:** Uses canonical full object syntax (`table ip ... chain ... comment "test"`).

### `comments_handles_0`
- **Purpose:** Ensures comments and handles coexist correctly in printed output.
- **Important symbols/config:** `-a` output must include `# handle N`; plain `list` must exclude handle while keeping comment.
- **Dependencies:** `grep` regex with `[[:digit:]]$`, `set -e`.
- **Integration role:** Tests printer mode differences (`list` vs `-a list`) when comments are present.
- **Risks:** Regex assumes handle appears at line end; fragile if output formatting changes.
- **Study notes:** Dual assertion pattern is useful for checking both inclusion and exclusion behavior.

### `comments_objects_0`
- **Purpose:** Tests comment support across stateful objects and enforces max comment length boundary.
- **Important symbols/config:** `COMMENT128` boundary string; expects success at 128 bytes and failure at 129; objects: `quota`, `counter`, `ct helper`, `ct expectation`, `limit`, `synproxy`.
- **Dependencies:** `NFT_TEST_HAVE_comment` gate; parser validation for object comments.
- **Integration role:** Broad coverage for object comment parsing/validation and length constraints.
- **Risks:** Byte-length assumption can be subtle with non-ASCII (here ASCII-only, so safe); checks exit code `1` specifically.
- **Study notes:** Strong negative+positive boundary test; good template for other field size limits.

### `comments_objects_dup_0`
- **Purpose:** Verifies duplicate `comment` fields on a single object are rejected.
- **Important symbols/config:** Repeats per object type; each `$NFT -f -` must fail, otherwise script exits `1`.
- **Dependencies:** Parser semantic validation for duplicate attributes.
- **Integration role:** Prevents ambiguous/invalid object metadata definitions.
- **Risks:** Uses `$?` without `set -e`; deliberate, but easy to misread in maintenance.
- **Study notes:** Negative tests are explicit and repetitive; could be table-driven if refactoring test style.

### `comments_table_0`
- **Purpose:** Checks table-level comment syntax acceptance.
- **Important symbols/config:** `NFT_TEST_HAVE_comment` gate; inline brace syntax with escaped quotes/semicolon.
- **Dependencies:** Parser support for table comments.
- **Integration role:** Completes comment coverage at table scope.
- **Risks:** No output verification; only validates command success.
- **Study notes:** Minimal syntax probe, useful as fast regression check.

### `delete_object_handles_0`
- **Purpose:** Validates deleting stateful objects by numeric handle across families (`ip`, `ip6`).
- **Important symbols/config:** Extracts handles via `$NFT -a list ruleset | awk ... $NF`; deletes `counter` and `quota` by handle; compares exact final ruleset to `EXPECTED`.
- **Dependencies:** Stable `-a` output shape, `awk`, `$DIFF`, process substitution.
- **Integration role:** Exercises handle-based mutation path and confirms unaffected objects persist.
- **Risks:** `awk '/name/{print $NF}'` can misselect if names collide or output layout changes.
- **Study notes:** Good end-to-end mutation+state assertion pattern with full ruleset comparison.

### `handles_0`
- **Purpose:** Confirms rule handles are shown when explicitly requested with `-a`.
- **Important symbols/config:** Grep for `accept # handle <digits>` at line end.
- **Dependencies:** `nft` print mode behavior, `grep` regex.
- **Integration role:** Baseline contract for annotated listing output.
- **Risks:** Format-sensitive regex; may fail on benign printer changes.
- **Study notes:** Companion to `handles_1` for positive/negative coverage.

### `handles_1`
- **Purpose:** Confirms handles are hidden in normal `list` output.
- **Important symbols/config:** Subshell grep success triggers `exit 1`; explicit `exit 0` on expected absence.
- **Dependencies:** `nft` default print behavior.
- **Integration role:** Guards UX/API distinction between default and annotated listing.
- **Risks:** Also format-sensitive; absence check depends on exact textual marker.
- **Study notes:** Clean negative assertion idiom for shell tests.

### `log_prefix_0`
- **Purpose:** Validates macro expansion inside `log prefix` string with special characters/comma text.
- **Important symbols/config:** `define test`, `define foo`; prefix `"invalid $test $foo:"`; parsed via `$NFT -f -`.
- **Dependencies:** `nft` preprocessor/define substitution and log expression parser.
- **Integration role:** Covers interaction between symbol definitions and logging configuration.
- **Risks:** No runtime/log-output assertion; only parse/load success checked.
- **Study notes:** Good parser regression target for quoted strings containing expanded tokens.

### `update_object_handles_0`
- **Purpose:** Tests stateful object update semantics by re-adding same-named objects with new values.
- **Important symbols/config:** `NFT_TEST_HAVE_stateful_object_update` gate; duplicate `add counter` and `add quota` calls; final expected quota is updated to `50 mbytes`.
- **Dependencies:** Object-update feature support, exact ruleset rendering, `$DIFF`.
- **Integration role:** Ensures idempotent/replace behavior for mutable stateful objects.
- **Risks:** Assumes second `add` updates (not errors) under feature gate; exact string compare is strict.
- **Study notes:** Effective behavior contract test for update-enabled builds.

