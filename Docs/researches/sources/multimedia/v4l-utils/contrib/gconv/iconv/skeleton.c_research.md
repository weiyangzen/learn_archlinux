# Research: sources/multimedia/v4l-utils/contrib/gconv/iconv/skeleton.c

Source group: `group-026251-3d3287ee63f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/contrib/gconv/iconv/loop.c`

- **Purpose**: Macro-templated inner conversion loop framework used by charset modules to generate direction-specific, high-performance conversion functions with shared buffer checks, state handling, and error policy.
- **Important symbols/configuration**:
  - Required macros: `MIN_NEEDED_INPUT`, `MIN_NEEDED_OUTPUT`, `BODY`.
  - Optional sizing/name macros: `MAX_NEEDED_INPUT/OUTPUT`, `LOOPFCT`, `EXTRA_LOOP_DECLS`.
  - State/flags/data toggles: `LOOP_NEED_STATE`, `LOOP_NEED_FLAGS`, `LOOP_NEED_DATA`.
  - Lifecycle hooks: `INIT_PARAMS`, `UPDATE_PARAMS`, `REINIT_PARAMS`.
  - Error helpers: `STANDARD_FROM_LOOP_ERR_HANDLER`, `STANDARD_TO_LOOP_ERR_HANDLER`, `UNICODE_TAG_HANDLER`, `ignore_errors_p`.
  - Access helpers: `get16/get32`, `put16/put32`; auto-generates `_unaligned` variant via self-include when needed.
  - Optional single-byte fast path: `ONEBYTE_BODY` -> `gconv_btowc` and `FROM_ONEBYTE`.
- **Dependencies**:
  - Glibc gconv ABI/types (`struct __gconv_step`, `__gconv_step_data`, `__GCONV_*` statuses, flags).
  - `__gconv_transliterate` and/or older transliteration chain (`step_data->__trans`) depending on `__GLIBC_PREREQ(2,21)`.
  - Architecture/endian macros (`_STRING_ARCH_unaligned`, `__BYTE_ORDER`).
- **Integration role**:
  - Included by encoding modules after defining macros; emits inline loop(s) instead of standalone reusable C functions.
  - Cooperates with `skeleton.c` which orchestrates step chaining and calls generated `FROM_LOOP`/`TO_LOOP` functions.
  - Provides a fallback `*_single` function for incomplete multibyte carry-over handling.
- **Risks**:
  - Heavy macro contract: missing/incorrect macro definitions can silently generate wrong behavior.
  - Error-handling macros depend on exact loop control (`break/continue`) semantics; misuse in `BODY` can corrupt flow.
  - Unaligned and endian paths duplicate logic; portability bugs can hide in less-tested architectures.
  - State packing in `mbstate_t` (`__count` bits/lookahead bytes) is fragile if custom `STORE_REST/UNPACK_BYTES` are inconsistent.
- **Study notes**:
  - Read `BODY` implementations in concrete charset modules to understand actual conversion semantics.
  - Track when `result` is intentionally kept as `__GCONV_ILLEGAL_INPUT` under ignore-errors mode (iconv exit-code compatibility).
  - Examine generated normal vs `_unaligned` vs `_single` paths to reason about corner cases.

## `sources/multimedia/v4l-utils/contrib/gconv/iconv/skeleton.c`

- **Purpose**: Higher-level template that builds full gconv module entrypoints (`gconv_init`, `gconv`) around loop functions, handling direction selection, flushing, stateful behavior, transliteration context, and downstream step chaining.
- **Important symbols/configuration**:
  - Init/destructor controls: `DEFINE_INIT`, `DEFINE_FINI`, `CHARSET_NAME`, `FROM_DIRECTION`.
  - Per-direction sizing: `MIN/MAX_NEEDED_FROM/TO` and `FROM_LOOP_*` / `TO_LOOP_*` overrides.
  - Core loop hooks: `FROM_LOOP`, `TO_LOOP`, `ONE_DIRECTION`, `EXTRA_LOOP_ARGS`.
  - Stateful/reset hooks: `SAVE_RESET_STATE`, `RESET_INPUT_BUFFER`, `STORE_REST`, `EMIT_SHIFT_TO_INIT`.
  - Optional wrappers: `PREPARE_LOOP`, `END_LOOP`, `FUNCTION_NAME`, `FROM_ONEBYTE`.
  - Unaligned support detection via `POSSIBLY_UNALIGNED` and `_unaligned` loop variant dispatch.
- **Dependencies**:
  - Glibc gconv pipeline ABI: step arrays, `__gconv_fct`, flags (`__GCONV_IS_LAST`), invocation counters, `mbstate_t`.
  - Optional dynamic-link call pattern via `DL_CALL_FCT`/`PTR_DEMANGLE`.
  - Version-gated behavior with `__GLIBC_PREREQ(2,21)` around transliteration context handling.
- **Integration role**:
  - Acts as the module “driver”: runs local conversion loop, forwards produced bytes to next step, handles partial downstream consumption, rollback/retry, and flush propagation.
  - Bridges between inner-loop mechanics (`loop.c`) and multi-step conversion chains (`iconv` graph).
  - Implements mbtowc/wctomb-style incomplete-input continuation via `_single` loop functions.
- **Risks**:
  - Complex control flow around downstream partial consumption/rollback can cause subtle pointer/state desync if macros are wrong.
  - `RESET_INPUT_BUFFER` fast-path math assumes fixed-width divisibility; custom encodings outside assumptions may regress error recovery.
  - Stateful converters rely on correct `SAVE_RESET_STATE` and rest-byte persistence; incorrect implementations can break reentrancy and `mbsinit` semantics.
  - Behavior differs with glibc version feature gates, increasing maintenance/testing surface.
- **Study notes**:
  - Follow main `FUNCTION_NAME` path in two modes: `do_flush != 0` vs normal conversion.
  - Trace one full round: local loop -> downstream `fct` -> error/rollback branch.
  - Validate how `consume_incomplete` interacts with `state->__count & 7` and `STORE_REST` for multibyte encodings.

