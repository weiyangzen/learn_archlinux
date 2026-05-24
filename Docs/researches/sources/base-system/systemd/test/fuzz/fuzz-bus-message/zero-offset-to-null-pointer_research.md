# Research: sources/base-system/systemd/test/fuzz/fuzz-bus-message/zero-offset-to-null-pointer

Source group: `group-008905-ec10bf9cf9cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/fuzz/fuzz-bus-message/crash-array`
- **Purpose**: Regression seed for array/container parsing around nested signatures (`(xb((bbbs...` appears in payload).
- **Important symbols/config**: Exercises `bus_message_from_malloc()`, `message_parse_fields()`, `sd_bus_message_dump[_json]()`, `sd_bus_message_rewind()`, and container readers like `sd_bus_message_enter_container()`.
- **Dependencies**: D-Bus header/body parsing (`BusMessageHeader`, root signature field `"g"`), array length handling via `BUS_MESSAGE_BSWAP32`.
- **Integration role**: Crafted corpus input auto-registered by `test/fuzz/meson.build` for `fuzz-bus-message`.
- **Risks**: Array length/index mismatch, nested container state corruption, incorrect end-of-array checks.
- **Study notes**: Compare against `crash-array-offset` and `crash-array-field-skip` for different array failure modes.

### FILE: `.../crash-array-field-skip`
- **Purpose**: Targets field skipping and recursive signature walking (many repeated structured segments + strings like `foo/waldo/after`).
- **Important symbols/config**: `message_skip_fields()` recursion and depth checks; `message_peek_field_*()` alignment/length validation.
- **Dependencies**: Header field variant format `(yv)` and signature parsing (`validate_signature`, `signature_element_length`).
- **Integration role**: Regression for parser behavior when skipping unknown/complex fields.
- **Risks**: Incorrect skip cursor movement (`ri`) causing overread/underread; container depth stress.
- **Study notes**: Good seed for validating fixes around unknown header-field handling.

### FILE: `.../crash-array-offset`
- **Purpose**: Minimal seed for array offset/alignment corner cases (`(aaaiaaaaah)` signature-like tail).
- **Important symbols/config**: `message_peek_body()` alignment path, `bus_message_enter_array()`.
- **Dependencies**: Endianness swap macros and body offset calculations.
- **Integration role**: Small repro for offset math regressions.
- **Risks**: Misaligned read index, wrong array-size cursor.
- **Study notes**: Pair with `crash-offset-table` to separate body-offset vs header-offset issues.

### FILE: `.../crash-empty-string`
- **Purpose**: Empty-string/short-string handling with many `s` elements in signature (`(abssssssssh)`).
- **Important symbols/config**: `message_peek_field_string()`, `validate_string()/validate_nul()`.
- **Dependencies**: String length (`uint32_t`) + NUL termination checks.
- **Integration role**: Regression for string boundary handling.
- **Risks**: Zero-length string parsing bugs, bad NUL handling.
- **Study notes**: Useful to test strictness differences between body string and header string parsing.

### FILE: `.../crash-empty-struct`
- **Purpose**: Struct/container traversal with effectively empty/degenerate content.
- **Important symbols/config**: `bus_message_enter_struct()`, `sd_bus_message_exit_container()`, `message_end_of_signature()`.
- **Dependencies**: Struct signature delimiters and 8-byte struct alignment.
- **Integration role**: Regression for struct enter/exit state correctness.
- **Risks**: Exit with unfinished signature (`-EBUSY` path), container index drift.
- **Study notes**: Compare with `timeout-empty-struct` for heavier variant of same class.

### FILE: `.../crash-mem-overread`
- **Purpose**: Very small malformed body (`(aqv)`) likely to hit bounds checks early.
- **Important symbols/config**: `message_peek_fields()`, `message_peek_body()` boundary guards.
- **Dependencies**: `fields_size/body_size` consistency from `message_from_header()`.
- **Integration role**: Regression for read-boundary robustness.
- **Risks**: Out-of-bounds reads if index arithmetic regresses.
- **Study notes**: Good canary for sanitizer overread regressions.

### FILE: `.../crash-nesting`
- **Purpose**: Container nesting stress (`(qqqq...iv)` forms of increasing depth/width).
- **Important symbols/config**: `BUS_CONTAINER_DEPTH` enforcement in `sd_bus_message_enter_container()`, recursive skip/read.
- **Dependencies**: Signature parser + container stack (`m->containers`, `m->n_containers`).
- **Integration role**: Regression for deep nesting behavior.
- **Risks**: Stack/heap growth, excessive recursion, non-terminating traversal.
- **Study notes**: Validate both rejection path (`-EBADMSG`) and non-crash behavior.

### FILE: `.../crash-offset-table`
- **Purpose**: Header offset-table/pathological header-fields sample (`(abv)` tail).
- **Important symbols/config**: `message_extend_fields()`, `header_offsets[]`, `n_header_offsets`.
- **Dependencies**: Field alignment/padding checks in `message_peek_fields()`.
- **Integration role**: Regression for header-field offset bookkeeping.
- **Risks**: Offset overflow or inconsistent field cursor.
- **Study notes**: Inspect alongside `crash-return-value` which also mutates complex header/body combos.

### FILE: `.../crash-return-value`
- **Purpose**: Large structured regression around method-return/error-style header semantics and complex body.
- **Important symbols/config**: `message_parse_fields()` checks for `BUS_MESSAGE_HEADER_REPLY_SERIAL`, signature `"g"`, UNIX FD count, plus body container walking.
- **Dependencies**: Message type rules (method return/error invariants) and reply-cookie validation.
- **Integration role**: High-coverage seed for combined header/body validation.
- **Risks**: Incorrect return-value validation, parser state corruption after partial failures.
- **Study notes**: SHA differs from `message1`; this is a mutated derivative, not duplicate.

### FILE: `.../crash-return-value-again`
- **Purpose**: Smaller alternative repro for return-value/parser robustness with dense malformed bytes.
- **Important symbols/config**: Same core entry (`bus_message_from_malloc`) + header sanity checks (`version/type/endian/serial`).
- **Dependencies**: Early header validation and signature parse fallbacks.
- **Integration role**: Secondary guard against regressions after fixes for main return-value case.
- **Risks**: Integer/length edge behavior from compact malformed layout.
- **Study notes**: Keep as independent seed; different size/shape catches different codegen/optimizer effects.

### FILE: `.../crash-unsigned-wraparound`
- **Purpose**: Explicit unsigned overflow/wraparound regression.
- **Important symbols/config**: Arithmetic guards in `message_peek_fields()`, `message_peek_field_*()`, size computations around `ALIGN8`.
- **Dependencies**: `size_t`/`uint32_t` boundary checks and overflow-avoidance branches.
- **Integration role**: Regression for integer safety hardening.
- **Risks**: Wraparound turning invalid lengths into small valid-looking indexes.
- **Study notes**: Track with UBSan/ASan to ensure no silent truncation paths reappear.

### FILE: `.../issue-23486-case-1`
- **Purpose**: Reproducer for upstream issue 23486 (case 1).
- **Important symbols/config**: Minimal malformed header+field content; likely targets early parse/field-signature handling.
- **Dependencies**: `message_parse_fields()` and field signature/type matching.
- **Integration role**: Issue-specific regression pin.
- **Risks**: Reopening previously fixed crash/invalid-access condition.
- **Study notes**: Treat together with cases 2/3 as a triad; do not collapse to one seed.

### FILE: `.../issue-23486-case-2`
- **Purpose**: Alternate minimal reproducer for issue 23486.
- **Important symbols/config**: Very short payload to hit distinct fast-fail branch.
- **Dependencies**: Header sanity + field cursor bounds.
- **Integration role**: Guards a separate edge path from case 1.
- **Risks**: Fixes that only address one malformed shape.
- **Study notes**: Valuable for ensuring no assumptions about minimum field layout.

### FILE: `.../issue-23486-case-3`
- **Purpose**: Third variant of issue 23486 reproducer.
- **Important symbols/config**: Compact malformed bytes with different type/layout markers.
- **Dependencies**: Same parser front door, likely different branch in signature/value decoding.
- **Integration role**: Completes coverage for reported issue family.
- **Risks**: Branch-specific regression despite passing case 1/2.
- **Study notes**: Keep all three in CI fuzz regression corpus.

### FILE: `.../leak-container-exit`
- **Purpose**: Regression for container-exit cleanup/leak behavior (name indicates resource-lifetime bug).
- **Important symbols/config**: `sd_bus_message_exit_container()`, `message_free_last_container()`, `message_quit_container()`.
- **Dependencies**: Container stack ownership (`signature`, `peeked_signature`, `array_size` pointer).
- **Integration role**: Ensures parse failures or early exits do not leak container allocations/state.
- **Risks**: Memory leaks, stale indices after failed exits.
- **Study notes**: Binary close to `message1` but with targeted mutations around container sections.

### FILE: `.../message1`
- **Purpose**: Baseline complex crafted message used as general high-coverage seed.
- **Important symbols/config**: Rich signature content (`{yv}`, structs, arrays, strings) exercises many read paths.
- **Dependencies**: Full pipeline: header parse -> field parse -> dump -> JSON dump -> rewind.
- **Integration role**: Anchor corpus sample from which multiple crash variants appear derived.
- **Risks**: Broad parser surface; can expose state-machine regressions after refactors.
- **Study notes**: Use as control when minimizing related crash files.

### FILE: `.../oss-fuzz-14016`
- **Purpose**: Imported OSS-Fuzz reproducer (ID 14016), very large stress input.
- **Important symbols/config**: Heavy container/signature traversal and skip logic under large body load.
- **Dependencies**: Recursion/depth enforcement, array-size validation, long-run parser stability.
- **Integration role**: Real-world fuzz-found crash regression; likely exercises performance + correctness.
- **Risks**: Timeout risk, high CPU path, deep recursion/state explosion.
- **Study notes**: Keep sanitizer+timeout thresholds in mind; this is a stress corpus entry (~49KB).

### FILE: `.../oss-fuzz-19446`
- **Purpose**: Minimal OSS-Fuzz reproducer (ID 19446), tiny malformed container marker (`(v)` visible).
- **Important symbols/config**: Fast-path malformed handling in container peek/enter.
- **Dependencies**: Header validity and short-body boundary checks.
- **Integration role**: Complements large OSS-Fuzz repro with minimal edge case.
- **Risks**: Tiny-input bugs often regress via “fast-path” refactors.
- **Study notes**: Good for quick smoke regression before running large corpus.

### FILE: `.../timeout-empty-struct`
- **Purpose**: Timeout-oriented variant of empty-struct/container case.
- **Important symbols/config**: Recursive skip/container traversal (`message_skip_fields`, enter/exit loops).
- **Dependencies**: Container depth and array progress checks preventing non-advancing loops.
- **Integration role**: Performance-regression guard (hang/non-termination), not only crash guard.
- **Risks**: Infinite/near-infinite parse loops on malformed nested signatures.
- **Study notes**: Compare diff versus `message1`; mutations concentrate around struct/array delimiters.

### FILE: `.../zero-offset-to-null-pointer`
- **Purpose**: Regression for offset-to-pointer translation edge case (name indicates zero-offset/null interaction).
- **Important symbols/config**: Offset/index calculations in body access and container begin/end tracking.
- **Dependencies**: `message_peek_body()`, alignment, and pointer arithmetic safety.
- **Integration role**: Guards against null/near-null derived pointer dereference from malformed offsets.
- **Risks**: Null pointer deref, invalid mapped pointer, corrupted `rindex`.
- **Study notes**: Test with ASan/UBSan; these bugs can appear as intermittent depending on allocator/layout.

**Cross-cutting integration note**
- All files are consumed by `src/libsystemd/sd-bus/fuzz-bus-message.c` via `LLVMFuzzerTestOneInput()`, which calls `bus_message_from_malloc()`, dumps message/JSON, then rewinds. Meson (`test/fuzz/meson.build`) auto-adds every file under `test/fuzz/fuzz-bus-message/` as a regression corpus input.

