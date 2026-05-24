# Research: sources/base-system/util-linux/tests/expected/libmount/context-utab-py-mount-uhelper-subvol

Source group: `group-009339-1af70f7bd7ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context`
- Purpose/role: Golden output for libmount context harness lifecycle (device init, partition/filesystem setup, test run).
- Signals/deps/risks/study: Key markers are `Init device`, `Create partitions`, `Create filesystem`, `...done.`; depends on test scaffolding output stability; risk is brittle string matching if setup logs change.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-X-comment`
- Purpose/role: Expected success case for mount with `X-*` comment-like option handling.
- Signals/deps/risks/study: Single sentinel `successfully mounted`; integrates with option parser/comment passthrough tests; risk is false positives due to minimal assertion surface.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-mount-by-devname`
- Purpose/role: Golden for mount by device node path.
- Signals/deps/risks/study: Sentinel `successfully mounted`; depends on device-resolution path in context API; study with UUID/label variants for parity.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-mount-by-label`
- Purpose/role: Golden for mount by filesystem label.
- Signals/deps/risks/study: Sentinel `successfully mounted`; validates tag lookup path (`LABEL=` style); risk from environment-specific label discovery behavior.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-mount-by-uuid`
- Purpose/role: Golden for mount/unmount by UUID.
- Signals/deps/risks/study: `successfully mounted` + `successfully umounted`; validates both attach and cleanup path; typo-like `umounted` is intentional expected literal.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-mount-flags`
- Purpose/role: Golden for remount/flag transitions.
- Signals/deps/risks/study: Asserts option strings `ro,nosuid,noexec`, `rw,nosuid,noexec`, `rw,relatime`; depends on option normalization order; risk from kernel-dependent default flags.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-mount-loopdev`
- Purpose/role: Golden for loop-device-backed mount lifecycle.
- Signals/deps/risks/study: Mount + umount success sentinels; depends on loop setup helper behavior; risk if loop allocation policy changes.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-py`
- Purpose/role: Python binding equivalent of context harness lifecycle test.
- Signals/deps/risks/study: Mirrors C harness markers (`Init device`…`...done.`); integration check for binding parity; risk from drift between C and Python wrappers.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-py-mount-by-devname`
- Purpose/role: Python binding mount-by-devname golden.
- Signals/deps/risks/study: `successfully mounted`; validates binding route to same libmount API; compare with C test for consistency.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-py-mount-by-label`
- Purpose/role: Python binding mount-by-label golden.
- Signals/deps/risks/study: `successfully mounted`; depends on label resolution path exposed to Python; risk from binding argument conversion edge cases.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-py-mount-by-uuid`
- Purpose/role: Python mount/unmount by UUID golden.
- Signals/deps/risks/study: `successfully mounted` and `successfully umounted`; validates cleanup in wrapper; minimal output means failures outside stdout may be missed.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-py-mount-flags`
- Purpose/role: Python mount flags behavior golden.
- Signals/deps/risks/study: Checks `ro,nosuid,noexec` then `rw,nosuid,noexec`; integration parity with C flag logic; risk from ordering/canonicalization changes.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-py-mount-loopdev`
- Purpose/role: Python loop device mount lifecycle golden.
- Signals/deps/risks/study: Mount/umount success sentinels; depends on loop handling via bindings; compare with non-Python variant.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-py-umount-by-devname`
- Purpose/role: Python unmount targeting by source device.
- Signals/deps/risks/study: `successfully umounted`; validates lookup key path; risk when duplicate sources exist.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-py-umount-by-mountpoint`
- Purpose/role: Python unmount targeting by mountpoint.
- Signals/deps/risks/study: `successfully umounted`; integration with target-path resolution; edge-case risk for trailing slash normalization.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-py-x-mount.mkdir`
- Purpose/role: Python test for mount with `x-mount.mkdir` behavior.
- Signals/deps/risks/study: `successfully mounted`; depends on helper option processing and mountpoint auto-creation; risk from privilege/fs permissions.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-umount-by-devname`
- Purpose/role: C-side unmount by device-source golden.
- Signals/deps/risks/study: `successfully umounted`; checks source-based unmount selector; risk with multi-mount same source.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-umount-by-mountpoint`
- Purpose/role: C-side unmount by target path golden.
- Signals/deps/risks/study: `successfully umounted`; validates target matching; compare with devname variant for selector precedence.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-utab`
- Purpose/role: Harness lifecycle for tests that include utab interactions.
- Signals/deps/risks/study: Starts at partition/filesystem creation (no `Init device` line), then `Do tests...`; depends on user mount table logic.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-utab-mount-by-devname`
- Purpose/role: utab-aware mount by device golden.
- Signals/deps/risks/study: `successfully mounted`; integration point is mount + utab update path.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-utab-mount-uhelper`
- Purpose/role: utab mount with userspace helper metadata.
- Signals/deps/risks/study: `successfully mounted`; depends on `uhelper` option propagation into utab.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-utab-mount-uhelper-subvol`
- Purpose/role: utab mount with helper + subvolume context.
- Signals/deps/risks/study: `successfully mounted`; tests richer option combinations; risk in option encoding/escaping.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-utab-py`
- Purpose/role: Python binding lifecycle for utab scenario.
- Signals/deps/risks/study: `Create partitions`/`Create filesystem`/`...done.` markers; validates Python parity for utab flows.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-utab-py-mount-by-devname`
- Purpose/role: Python utab mount by devname golden.
- Signals/deps/risks/study: `successfully mounted`; checks wrapper + utab write behavior.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-utab-py-mount-uhelper`
- Purpose/role: Python utab helper-option mount golden.
- Signals/deps/risks/study: `successfully mounted`; integration with helper option persistence.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-utab-py-mount-uhelper-subvol`
- Purpose/role: Python utab helper+subvol mount golden.
- Signals/deps/risks/study: `successfully mounted`; same semantic coverage as C counterpart via bindings.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-utab-py-umount`
- Purpose/role: Python utab unmount baseline golden.
- Signals/deps/risks/study: `successfully umounted`; validates utab cleanup path through wrapper.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-utab-py-umount-by-devname`
- Purpose/role: Python utab unmount by source.
- Signals/deps/risks/study: `successfully umounted`; selector-specific cleanup check.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-utab-py-umount-subvol`
- Purpose/role: Python utab unmount for subvolume scenario.
- Signals/deps/risks/study: `successfully umounted`; risk around subvol identity mapping.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-utab-umount`
- Purpose/role: C utab unmount baseline expected output.
- Signals/deps/risks/study: `successfully umounted`; integration with utab state mutation.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-utab-umount-by-devname`
- Purpose/role: C utab unmount by device expected output.
- Signals/deps/risks/study: `successfully umounted`; selector behavior test.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-utab-umount-subvol`
- Purpose/role: C utab subvolume unmount expected output.
- Signals/deps/risks/study: `successfully umounted`; edge-case around btrfs-style subvolume references.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/context-x-permanent`
- Purpose/role: Expected success for `x-*` permanent option handling.
- Signals/deps/risks/study: `successfully mounted`; indicates option pass-through accepted.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/debug-set-from-code`
- Purpose/role: Golden for programmatic debug mask set.
- Signals/deps/risks/study: Hex mask `0x00000016`; compare with env-set variants for precedence/parity.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/debug-set-from-env-int`
- Purpose/role: Golden for debug mask set from integer env var.
- Signals/deps/risks/study: `0x00000016`; validates env parser (numeric path).

### FILE: `sources/base-system/util-linux/tests/expected/libmount/debug-set-from-env-str`
- Purpose/role: Golden for debug mask set from string env var.
- Signals/deps/risks/study: `0x00000016`; validates symbolic/string debug parser path.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/lock`
- Purpose/role: Locking behavior/performance sentinel.
- Signals/deps/risks/study: Numeric output `50000` likely iteration/count assertion; risk if timing/loop constants change.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/loop`
- Purpose/role: Baseline loop mount setup success.
- Signals/deps/risks/study: `Success`; minimal integration check for loop auto-assignment.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/loop-conflict`
- Purpose/role: Loop conflict detection behavior.
- Signals/deps/risks/study: Expects explicit conflict message plus overall `Success`; validates negative-path diagnostics and graceful handling.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/loop-dev-loop`
- Purpose/role: Loop behavior when source already looks like loop device.
- Signals/deps/risks/study: `Success`; integration with loop detection heuristics.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/loop-explicit-rw`
- Purpose/role: Loop mount with explicit rw options.
- Signals/deps/risks/study: `Success`; confirms option application does not break loop attach.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/loop-file`
- Purpose/role: Loop mount from regular file.
- Signals/deps/risks/study: `Success`; canonical file-backed loop path.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/loop-file-o-loop`
- Purpose/role: File-backed loop with `-o loop`.
- Signals/deps/risks/study: `Success`; validates explicit user request path.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/loop-o-loop-val`
- Purpose/role: Loop option with explicit loop device value.
- Signals/deps/risks/study: `Success`; checks parser and allocator respect explicit value.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/loop-o-loop-val-conflict`
- Purpose/role: Explicit loop value conflict path.
- Signals/deps/risks/study: Expects `failed to set up loop device` plus `Success`; negative-path diagnostic coverage.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/loop-o-loop-val-initialized`
- Purpose/role: Conflict when explicit loop already initialized/overlapping.
- Signals/deps/risks/study: Expects `overlapping loop device exists`; confirms collision guard behavior.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/loop-overlay`
- Purpose/role: Multi-step overlap scenario for loop mounts.
- Signals/deps/risks/study: Includes narrative markers (`second should fail`, `should succeed`, `both should fail`) and overlap diagnostics; useful to study sequence-dependent loop reuse rules.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/loop-reuse`
- Purpose/role: Loop device reuse success path.
- Signals/deps/risks/study: `Success`; validates reuse logic instead of unnecessary allocation.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-append`
- Purpose/role: Option-list append behavior with quoted comma value.
- Signals/deps/risks/study: Shows tokenized entries, notably `context='foo,bar,gogo'`; validates list node ordering and value preservation.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-append-empty-value`
- Purpose/role: Append option with empty value semantics.
- Signals/deps/risks/study: `ddd` remains `(null)`; distinguishes empty assignment vs absent value.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-append-value`
- Purpose/role: Append option with explicit value replacement.
- Signals/deps/risks/study: `ddd='DDD'`; validates mutation of terminal entry.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-get`
- Purpose/role: Retrieve option lists across view filters.
- Signals/deps/risks/study: Outputs `Default`, `All`, `Unknown`, `Helpers`; integration with option-class filtering maps.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-get-flg-linux`
- Purpose/role: Linux flag-bit extraction from option list.
- Signals/deps/risks/study: Hex `0x00000008`; ties parser tokens to kernel mount flag map.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-get-flg-user`
- Purpose/role: User-space flag-bit extraction.
- Signals/deps/risks/study: Hex `0x0000000c`; validates user map separation from Linux map.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-get-str`
- Purpose/role: String rendering from option list with defaults.
- Signals/deps/risks/study: `Default` and `All` include `defaults`; verifies synthetic/default option handling.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-get-str-linux`
- Purpose/role: Linux-map-specific string extraction.
- Signals/deps/risks/study: Includes annotated mask `[0x00000008]`, `Unknown: (null)`, `Helpers` subset; useful for map-partition logic study.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-get-str-user`
- Purpose/role: User-map-specific string extraction.
- Signals/deps/risks/study: Annotated mask `[0x0000000c]`; validates user option subset (`noauto,user`) filtering.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-get-value`
- Purpose/role: Value-oriented retrieval variant.
- Signals/deps/risks/study: Same rendered sets as `optlist-get`; suggests shared path for non-empty token/value retention.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-prepend`
- Purpose/role: Prepend behavior for option-list nodes.
- Signals/deps/risks/study: `ddd` appears at `#01`; checks stable ordering after head insertion.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-prepend-empty-value`
- Purpose/role: Prepend with empty-value token.
- Signals/deps/risks/study: `ddd` still `(null)`; confirms empty handling at list head.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-prepend-list`
- Purpose/role: Prepend multi-item list.
- Signals/deps/risks/study: New head sequence `ddd, eee=EEE, fff`; validates batch prepend preserving given order.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-prepend-value`
- Purpose/role: Prepend single option with explicit value.
- Signals/deps/risks/study: `ddd='DDD'` at head; checks value binding with prepend path.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-remove`
- Purpose/role: Negative/usage-path golden for remove test invocation.
- Signals/deps/risks/study: Expects CLI usage text from `test_mount_optlist`; indicates invalid args or unsupported remove mode in this harness.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-remove-empty-value`
- Purpose/role: Usage-path golden for remove-empty-value variant.
- Signals/deps/risks/study: Same usage block; test primarily guards command-line contract/stability of help text.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-remove-quoted`
- Purpose/role: Usage-path golden for quoted remove variant.
- Signals/deps/risks/study: Same usage output; confirms parser rejects this invocation mode consistently.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-remove-value`
- Purpose/role: Usage-path golden for remove-by-value variant.
- Signals/deps/risks/study: Same usage block; risk is brittle full-text comparison if help formatting changes.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-set`
- Purpose/role: Replace entire option list.
- Signals/deps/risks/study: Expected nodes `new,data,for,list`; validates full overwrite semantics.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-set-empty`
- Purpose/role: Set existing key to empty/null-like state.
- Signals/deps/risks/study: Only `bbb` remains with `(null)`; confirms pruning behavior.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-set-large`
- Purpose/role: Set long value edge-case in list API.
- Signals/deps/risks/study: Normalized to `bbb` `(null)` in expected output; suggests truncation/removal path under this test scenario.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-set-new`
- Purpose/role: Insert new key during set operation.
- Signals/deps/risks/study: Only `aaa` persists; validates targeted set/replace logic.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-set-new-empty`
- Purpose/role: Insert new key with empty value.
- Signals/deps/risks/study: `aaa` with `(null)`; distinguishes empty assignment semantics.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-set-new-end`
- Purpose/role: Set/insert at tail position.
- Signals/deps/risks/study: Only `ccc` remains; checks end-position update path.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-set-new-end-empty`
- Purpose/role: Tail insertion with empty value.
- Signals/deps/risks/study: `ccc` `(null)`; validates symmetry with non-empty tail set.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-set-remove`
- Purpose/role: Set operation that removes value payload.
- Signals/deps/risks/study: `bbb` `(null)`; confirms conversion from key=value to flag-like token.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optlist-set-small`
- Purpose/role: Short value set edge-case.
- Signals/deps/risks/study: Again results in `bbb` `(null)` for this scenario; study alongside `optstr-set-small` for list-vs-string API differences.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-append`
- Purpose/role: Append option to raw option string.
- Signals/deps/risks/study: Result keeps quoting for comma value: `context="foo,bar,gogo"`; validates escaping/serialization.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-append-empty-value`
- Purpose/role: Append with explicit empty assignment.
- Signals/deps/risks/study: Ends with `ddd=`; distinguishes empty from missing.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-append-value`
- Purpose/role: Append with concrete value.
- Signals/deps/risks/study: `ddd=DDD`; straightforward mutation of raw string.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-apply-linux`
- Purpose/role: Apply Linux-flag map to option string.
- Signals/deps/risks/study: Expects `flags: 0x00000400` and resulting `optstr`; integration between flag bits and serializer.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-apply-user`
- Purpose/role: Apply user-space flags map.
- Signals/deps/risks/study: `flags: 0x00000408` and `noexec,nosuid,user,nofail`; validates mixed kernel/user option composition.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-apply-user-Xx`
- Purpose/role: User apply path with both `x-*` and `X-*` options.
- Signals/deps/risks/study: `flags: 0x00022400`; confirms separate handling of small/large x namespaces.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-apply-user-large-X`
- Purpose/role: User apply with only `X-*` options.
- Signals/deps/risks/study: `flags: 0x00020000`; validates large-`X` bucket mapping.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-apply-user-small-x`
- Purpose/role: User apply with only `x-*` options.
- Signals/deps/risks/study: `flags: 0x00002000`; validates small-`x` bucket mapping.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-deduplicate`
- Purpose/role: Option-string deduplication behavior.
- Signals/deps/risks/study: Output keeps last/desired instances: `bbb,ccc,xxx,ddd,AAA=ccc,fff=eee`; important for merge conflict resolution logic.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-deduplicate-empty`
- Purpose/role: Dedup with empty value tokens.
- Signals/deps/risks/study: Preserves `AAA=`; confirms empty assignments survive dedup pass.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-flags`
- Purpose/role: Split computed flags into kernel vs userspace masks.
- Signals/deps/risks/study: `mountflags 0x...0e`, `userspace-mountflags 0x...2208`; core for option classification boundaries.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-get`
- Purpose/role: Presence query in option string.
- Signals/deps/risks/study: `found; name: aaa`; validates token matcher.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-get-value`
- Purpose/role: Extract option argument by key.
- Signals/deps/risks/study: `bbb` with `size=3 data=BBB`; validates value parsing and length accounting.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-match`
- Purpose/role: Matrix for boolean option matching semantics.
- Signals/deps/risks/study: Covers `no` negation, `+` required markers, empty cases; critical spec reference for matcher behavior.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-prepend`
- Purpose/role: Prepend option token to raw option string.
- Signals/deps/risks/study: Result starts `ddd,...`; validates head insertion.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-prepend-empty-value`
- Purpose/role: Prepend empty-value token.
- Signals/deps/risks/study: `ddd=` at start; confirms explicit empties preserved.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-prepend-list`
- Purpose/role: Prepend multiple tokens string-wise.
- Signals/deps/risks/study: `ddd,eee=EEE,fff` prefix ordering is significant.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-prepend-value`
- Purpose/role: Prepend key=value token.
- Signals/deps/risks/study: `ddd=DDD` prefix; checks serializer correctness.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-remove`
- Purpose/role: Remove key from option string.
- Signals/deps/risks/study: Result `bbb=BBB,ccc`; validates deletion without collateral reorder.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-remove-empty-value`
- Purpose/role: Remove token with empty assignment.
- Signals/deps/risks/study: Result `aaa,ccc`; checks empty-token matching.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-remove-quoted`
- Purpose/role: Remove quoted-value option safely.
- Signals/deps/risks/study: `context="..."` removed while others retained; escape/quote parsing risk area.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-remove-value`
- Purpose/role: Remove by exact value condition.
- Signals/deps/risks/study: Result `aaa,ccc`; validates selective key/value deletion.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-set-empty`
- Purpose/role: Set existing key to empty value in string API.
- Signals/deps/risks/study: `bbb=` retained; compares with optlist behavior that may convert to null.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-set-large`
- Purpose/role: Set large option value.
- Signals/deps/risks/study: `bbb=XXX-YYY-ZZZ`; tests buffer/path length handling.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-set-new`
- Purpose/role: Add new key=value near start.
- Signals/deps/risks/study: `aaa=XXX,bbb=BBB,ccc`; validates insertion policy.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-set-new-empty`
- Purpose/role: Add new key with empty value.
- Signals/deps/risks/study: `aaa=,bbb=BBB,ccc`; explicit empty assignment preserved.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-set-new-end`
- Purpose/role: Set new key at end.
- Signals/deps/risks/study: Tail `ccc=XXX`; checks append path.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-set-new-end-empty`
- Purpose/role: Tail set with empty value.
- Signals/deps/risks/study: Tail `ccc=`; edge-case for serializer trailing token.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-set-remove`
- Purpose/role: Remove value but retain key token.
- Signals/deps/risks/study: `bbb` becomes valueless token; semantically different from full removal.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-set-small`
- Purpose/role: Set short value in string API.
- Signals/deps/risks/study: `bbb=X`; small-buffer path.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/optstr-split`
- Purpose/role: Split options into user/VFS/FS classes.
- Signals/deps/risks/study: Outputs three partitions (`user`, `vfs`, `fs`); core integration point for mount option routing.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabdiff-mount`
- Purpose/role: Table diff output for mount additions.
- Signals/deps/risks/study: Marks `MOUNTED`; includes path-with-newline case (`/mnt/test/foo\nbar`); tests diff formatter robustness.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabdiff-move`
- Purpose/role: Table diff output for move + unmount.
- Signals/deps/risks/study: `MOVED to ...` and `UMOUNTED`; validates rename detection and stale-entry removal.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabdiff-remount`
- Purpose/role: Table diff output for remount option change.
- Signals/deps/risks/study: Includes full before/after option strings; key for detecting semantic option deltas, not just presence.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabdiff-umount`
- Purpose/role: Table diff output for unmounts.
- Signals/deps/risks/study: `UMOUNTED` markers for removed entries; baseline negative diff behavior.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-copy`
- Purpose/role: Verify fs entry deep-copy fidelity.
- Signals/deps/risks/study: `ORIGINAL` vs `COPY` blocks identical (`source/target/fstype/optstr/freq/pass`); ensures struct clone completeness.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-find-fs`
- Purpose/role: Index lookup validation.
- Signals/deps/risks/study: `/home/kzak index is 27`; depends on deterministic parse order.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-find-pair`
- Purpose/role: Find entry by source-target pair.
- Signals/deps/risks/study: Returns ext4 `/dev/mapper/kzak-home` -> `/home/kzak`; verifies dual-key lookup.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-find-source`
- Purpose/role: Find by source selector.
- Signals/deps/risks/study: Returns UUID `/boot` entry including `freq/pass`; checks fstab metadata retention.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-find-target`
- Purpose/role: Find by target mountpoint.
- Signals/deps/risks/study: Returns `/home/foo` entry; validates target normalization.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-find-target2`
- Purpose/role: Alternate target find case with trailing slash.
- Signals/deps/risks/study: `/any/foo/` auto/defaults result; tests canonicalization/trailing slash handling.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-find-target3`
- Purpose/role: Additional target lookup normalization case.
- Signals/deps/risks/study: Same expected as target2; likely regression guard for equivalent path forms.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-is-mounted-btrfs`
- Purpose/role: Multi-mount detection for btrfs-like shared source/subvol scenarios.
- Signals/deps/risks/study: Repeated `already mounted on ...` across many targets and devices; critical for duplicate mount detection logic.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-parse-fstab`
- Purpose/role: Canonical fstab parser output snapshot.
- Signals/deps/risks/study: Verifies parsed fields (`source,target,fstype,optstr,VFS-optstr,user-optstr,freq,pass`) across ext, swap, tmpfs, nfs, cifs; core parser integration baseline.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-parse-fstab-broken`
- Purpose/role: Parser behavior on malformed/incomplete fstab.
- Signals/deps/risks/study: Leading blank output plus partially parsed entries; one entry missing `pass`; verifies tolerant parsing without full abort.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-parse-fstab-full`
- Purpose/role: Full-fidelity fstab parse preserving comments and padding.
- Signals/deps/risks/study: Captures `Initial comment`, per-entry `comment`, `Trailing comment`; key for round-trip editing fidelity.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-parse-mountinfo`
- Purpose/role: Rich parser snapshot for `/proc/*/mountinfo`.
- Signals/deps/risks/study: Includes IDs, parents, devno, root, VFS/FS option splits, optional fields, propagation; foundational for runtime mount graph modeling.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-parse-mountinfo-nosrc`
- Purpose/role: mountinfo parse when source may be empty.
- Signals/deps/risks/study: Explicit blank `source:` for tmpfs entry; ensures parser handles kernel lines lacking source token.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-parse-mtab`
- Purpose/role: Legacy mtab parser output snapshot.
- Signals/deps/risks/study: Shows split of VFS/FS/user options and extreme long target path entry; tests robustness against pathological field lengths.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-parse-swaps`
- Purpose/role: `/proc/swaps` parser output.
- Signals/deps/risks/study: Fields `swaptype,size,usedsize,priority`; validates partition vs file classification.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-py-copy`
- Purpose/role: Python binding parity for entry-copy behavior.
- Signals/deps/risks/study: `ORIGINAL` and `COPY` identical; checks wrapper object duplication.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-py-find-pair`
- Purpose/role: Python pair lookup parity.
- Signals/deps/risks/study: Returns same ext4 mapping as C; confirms binding lookup semantics.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-py-find-source`
- Purpose/role: Python find-by-source parity.
- Signals/deps/risks/study: UUID `/boot` record with freq/pass; metadata accessibility via bindings.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-py-find-target`
- Purpose/role: Python find-by-target parity.
- Signals/deps/risks/study: `/home/foo` record; wrapper path normalization check.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-py-find-target2`
- Purpose/role: Python trailing-slash target lookup case.
- Signals/deps/risks/study: `/any/foo/` result; parity with C variant.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-py-find-target3`
- Purpose/role: Additional Python target normalization case.
- Signals/deps/risks/study: Same as target2; regression guard for path equivalence.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-py-parse-fstab`
- Purpose/role: Python parser binding snapshot for fstab.
- Signals/deps/risks/study: Mirrors C parsed entries and option-class fields; key for API parity.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-py-parse-fstab-broken`
- Purpose/role: Python parser behavior on broken fstab input.
- Signals/deps/risks/study: Mirrors tolerant partial parse; checks wrapper error propagation/continuation.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-py-parse-fstab-full`
- Purpose/role: Python full-fidelity fstab parse with comments.
- Signals/deps/risks/study: Preserves initial/trailing/per-entry comments; validates round-trip metadata in bindings.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-py-parse-mountinfo`
- Purpose/role: Python mountinfo parse parity snapshot.
- Signals/deps/risks/study: Contains same graph/option fields as C output; ensures wrappers expose full mount topology details.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-py-parse-mtab`
- Purpose/role: Python mtab parse parity snapshot.
- Signals/deps/risks/study: Includes very long overlay target path; robustness and parity with C parser.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-tags-fstab-dev`
- Purpose/role: Tag-resolution test where source may be unresolved/blank from device query.
- Signals/deps/risks/study: Empty `source:` with target `/mnt/mountpoint3`; tests failure-tolerant tag/device resolution path.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-tags-fstab-dev2label`
- Purpose/role: Device-to-label translation in fstab tag handling.
- Signals/deps/risks/study: Expects `source: LABEL=testLibmount`; validates canonicalization toward label form.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-tags-fstab-label`
- Purpose/role: Label-based source lookup in fstab tags.
- Signals/deps/risks/study: Keeps `LABEL=testLibmount`; baseline label tag behavior.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-tags-fstab-label2dev`
- Purpose/role: Label-to-device resolution scenario.
- Signals/deps/risks/study: Expected output still label form; indicates normalization policy prefers tag retention in this path.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-tags-fstab-label2uuid`
- Purpose/role: Label-to-UUID conversion scenario.
- Signals/deps/risks/study: Output remains label-form source; useful to study when conversion is intentionally not applied.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-tags-fstab-uuid`
- Purpose/role: UUID-tag source handling.
- Signals/deps/risks/study: `source: UUID=...`; baseline UUID tag parsing/serialization.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-tags-py-fstab-dev`
- Purpose/role: Python parity for unresolved device tag case.
- Signals/deps/risks/study: Empty `source:` expected; confirms wrapper consistency.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-tags-py-fstab-dev2label`
- Purpose/role: Python parity for device->label tagging.
- Signals/deps/risks/study: `LABEL=testLibmount`; binding mirrors C behavior.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-tags-py-fstab-label`
- Purpose/role: Python label source handling.
- Signals/deps/risks/study: Label retained in output; parity check.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-tags-py-fstab-label2dev`
- Purpose/role: Python label-to-device scenario.
- Signals/deps/risks/study: Still label-form expected; same normalization policy through bindings.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-tags-py-fstab-label2uuid`
- Purpose/role: Python label-to-UUID scenario.
- Signals/deps/risks/study: Output retains label-form source; validates consistent conversion policy.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/tabfiles-tags-py-fstab-uuid`
- Purpose/role: Python UUID tag handling.
- Signals/deps/risks/study: UUID source shown; parity with C.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/update-fstab-add`
- Purpose/role: Expected fstab content after add/update operation.
- Signals/deps/risks/study: Shows inserted option merge including quoted `context="some,selinux,junk"`; key for write-back order/canonicalization checks.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/update-fstab-replace`
- Purpose/role: Full fstab replacement result with comment preservation.
- Signals/deps/risks/study: Maintains leading/trailing comments and inserts new `LABEL=foo` fs entry; critical round-trip editor integration test.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/update-mtab-mount`
- Purpose/role: mtab update output after mount operations.
- Signals/deps/risks/study: New/modified entries with reordered option strings; checks append semantics and canonical option ordering.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/update-mtab-move`
- Purpose/role: mtab rewrite after move operations.
- Signals/deps/risks/study: Targets renamed (`/mnt/newfoo`, `/mnt/newbar`); verifies move propagation to table.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/update-mtab-remount`
- Purpose/role: mtab rewrite after remount option changes.
- Signals/deps/risks/study: Option transitions (`ro,noatime`, `rw,atime,nosuid`) captured; tests remount diff application to persisted table.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/update-mtab-umount`
- Purpose/role: mtab rewrite after unmount removals.
- Signals/deps/risks/study: Only remaining mounted rows retained; validates delete path.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/update-py-fstab-replace`
- Purpose/role: Python parity for full fstab replace/writeback.
- Signals/deps/risks/study: Textually matches C expected output including comments and new entry; ensures binding write API fidelity.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/update-utab-mount`
- Purpose/role: utab update after mount operations.
- Signals/deps/risks/study: Key-value row format (`SRC=... TARGET=... ROOT=... OPTS=...`) including `uhelper` and `loop=` options.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/update-utab-move`
- Purpose/role: utab update after move operations.
- Signals/deps/risks/study: Updated `TARGET=` paths while preserving source/options; checks move rewrite logic.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/update-utab-remount`
- Purpose/role: utab update after remount operations.
- Signals/deps/risks/study: Option set changes (e.g., loop helper dropped to `user` in one entry); validates remount metadata rewrite.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/update-utab-umount`
- Purpose/role: utab update after unmount.
- Signals/deps/risks/study: Only surviving entry remains; confirms utab cleanup semantics.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/utils-ends-with`
- Purpose/role: Utility predicate test for suffix match.
- Signals/deps/risks/study: Output `YES`; minimal sentinel for string helper correctness.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/utils-kernel-cmdline`
- Purpose/role: Kernel cmdline parsing utility behavior.
- Signals/deps/risks/study: Validates key/value finds (`selinux=0`, `root=UUID=...`) and misses (`selinux`, `ro=`); important for boot-option scanners.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/utils-match-fstype`
- Purpose/role: Positive filesystem-type matcher utility test.
- Signals/deps/risks/study: `MATCH`; baseline for fstype filter logic.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/utils-match-fstype-neg`
- Purpose/role: Negative fstype matcher case.
- Signals/deps/risks/study: `NOT-MATCH`; ensures exclusion semantics hold.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/utils-match-fstype-neg2`
- Purpose/role: Additional negative fstype matcher scenario.
- Signals/deps/risks/study: `NOT-MATCH`; regression guard for alternate negation/input form.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/utils-match-options`
- Purpose/role: Positive option matcher utility case.
- Signals/deps/risks/study: `MATCH`; validates options inclusion check.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/utils-match-options-list`
- Purpose/role: Option matcher against list-style criteria.
- Signals/deps/risks/study: `MATCH`; checks multi-token matching behavior.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/utils-match-options-neg`
- Purpose/role: Negation option matcher case.
- Signals/deps/risks/study: Output is `MATCH`, indicating this test expects negated condition to succeed.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/utils-match-options-neg-list`
- Purpose/role: Negative list matcher scenario expected to fail.
- Signals/deps/risks/study: `NOT-MATCH`; useful contrast with previous neg-list2 case.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/utils-match-options-neg-list2`
- Purpose/role: Alternate neg-list matcher scenario expected to pass.
- Signals/deps/risks/study: `MATCH`; documents subtle matcher semantics around negated token sets.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/utils-mountpoint`
- Purpose/role: Resolve mountpoint for a path utility test.
- Signals/deps/risks/study: `/proc: /proc`; confirms direct mountpoint identity.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/utils-mountpoint-root`
- Purpose/role: Root path mountpoint resolution.
- Signals/deps/risks/study: `/: /`; baseline root handling.

### FILE: `sources/base-system/util-linux/tests/expected/libmount/utils-mountpoint-subdir`
- Purpose/role: Subdirectory to owning mountpoint resolution.
- Signals/deps/risks/study: `/proc/sys/kernel: /proc`; validates ancestor mount lookup logic.

