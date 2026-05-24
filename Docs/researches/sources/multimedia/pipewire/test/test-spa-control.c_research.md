# Research: sources/multimedia/pipewire/test/test-spa-control.c

Source group: `group-025664-311fc14e0fb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/test/test-properties.c`
- **Purpose:** Exhaustive behavioral and ABI regression tests for `pw_properties` (creation, mutation, parsing, copying, serialization, updates).
- **Important symbols/config:** `PWTEST(...)`, `PWTEST_SUITE(properties)`, x86_64 LP64 ABI guard (`sizeof(struct pw_properties) == 24`), heavy use of `dict.n_items`, `flags`, and return-value semantics (`set`/`update` returning changed-count).
- **Dependencies:** `pwtest.h`, `pipewire/properties.h`, SPA helpers (`spa_streq`, `SPA_DICT_ITEM_INIT`, `SPA_N_ELEMENTS`, `spa_scnprintf`), libc file/memory APIs.
- **Integration role:** Locks down API contracts for core property handling used across PipeWire/SPA: parser behavior (`new_string`, JSON-like input), numeric/bool parse helpers, update/copy isolation, and serialization robustness.
- **Risks:** ABI checks run only on x86_64 LP64; tests inspect internals (`flags`, `dict.n_items`) which can make refactors noisy; parser behavior here effectively defines compatibility surface.
- **Study notes:** Key edge-case contracts: empty/null keys are rejected, `set(key,NULL)` removes key, unchanged set returns `0`, parse-bool accepts only literal lowercase `"true"`.

## FILE: `sources/multimedia/pipewire/test/test-pwtest.c`
- **Purpose:** Verifies compatibility shim for `sigabbrev_np` when the platform lacks it.
- **Important symbols/config:** `#ifndef HAVE_SIGABBREV_NP`, includes `pwtest-compat.c`, `PWTEST_SUITE(pwtest)`.
- **Dependencies:** `signal.h`, `pwtest.h`.
- **Integration role:** Ensures test framework portability by validating fallback signal-name mapping.
- **Risks:** Minimal functional scope; only compiled path for missing `HAVE_SIGABBREV_NP`.
- **Study notes:** Good indicator of how pwtest keeps platform-specific libc gaps isolated.

## FILE: `sources/multimedia/pipewire/test/test-spa-buffer.c`
- **Purpose:** ABI enum/size checks plus allocation/layout checks for SPA buffers, metas, and data areas.
- **Important symbols/config:** `buffer_abi_types`, `buffer_abi_sizes` (x86_64 LP64-gated), `buffer_alloc` with `spa_buffer_alloc_array`.
- **Dependencies:** `<spa/buffer/alloc.h>`, `<spa/buffer/buffer.h>`, `<spa/buffer/meta.h>`, alignment macros (`SPA_IS_ALIGNED`).
- **Integration role:** Protects wire-format and memory-layout assumptions critical for plugins and zero-copy media paths.
- **Risks:** ABI checks are architecture-specific; debug `fprintf` noise in tests; fixed test alignments/sizes may miss other allocator paths.
- **Study notes:** Verifies per-meta/data alignment and inherited metadata sizing, including cursor meta compound size macro.

## FILE: `sources/multimedia/pipewire/test/test-spa-control.c`
- **Purpose:** Tests control enum ABI and MIDI↔UMP conversion correctness, including SysEx chunking/state handling.
- **Important symbols/config:** `control_abi_types`, helpers `parse_midi`, `parse_ump`, stateful conversions via `spa_ump_from_midi` / `spa_ump_to_midi`.
- **Dependencies:** `<spa/control/control.h>`, `<spa/control/ump-utils.h>`, `alloca`, `spa_assert`.
- **Integration role:** Guards translation logic needed for modern MIDI 2.0/UMP interoperability.
- **Risks:** Helper parsers ignore `max_size` and assume valid hex formatting; malformed input could overrun in test helpers (not production code); suite name is `PWTEST_SUITE(spa_buffer)` (likely copy-paste naming inconsistency).
- **Study notes:** Stateful packetization is explicitly tested across continuation/start/end SysEx variants.

## FILE: `sources/multimedia/pipewire/test/test-spa-format.c`
- **Purpose:** Boundary-size tests for `spa_format_audio_ext_build/parse` on audio format structs.
- **Important symbols/config:** `audio_format_sizes` loops over buffer lengths to validate minimum required struct footprint for RAW and AAC subtypes.
- **Dependencies:** `<spa/param/audio/format-utils.h>`, `<spa/param/audio/format.h>`, POD builder APIs.
- **Integration role:** Ensures robust handling of partially available struct memory and safe parse/write limits.
- **Risks:** Relies on precise `offsetof`-based thresholds; future struct layout/subtype expansion may require synchronized updates.
- **Study notes:** Good model for ABI-safe parsing tests: sentinel fill (`0xf3`) verifies no overwrite past allowed size.

## FILE: `sources/multimedia/pipewire/test/test-spa-json.c`
- **Purpose:** Large conformance and robustness suite for SPA JSON parser/encoder, including relaxed syntax behavior and error location tracking.
- **Important symbols/config:** Type-check helpers (`check_type`), idempotency checks for end/error states, strict validator (`validate_strict_json`), corpus runner (`json_data`) via `PWTEST_DATA_DIR/test-spa-json.txt`.
- **Dependencies:** `<spa/utils/json.h>`, `<spa/utils/string.h>`, `<spa/utils/cleanup.h>`, locale APIs, memstream/getline.
- **Integration role:** Defines practical JSON dialect behavior used in SPA (strict + relaxed forms), including UTF-8/escape handling and numeric parsing/formatting semantics.
- **Risks:** Behavior intentionally diverges from strict JSON in places; large exception lists (`extra_success`, relaxed acceptance) can hide regressions if not curated; locale interactions are sensitive.
- **Study notes:** Valuable reference for exact parser contracts: idempotent parse error, parent error propagation, and distinction between parse-valid float vs strict JSON number (`spa_json_is_json_number`).

## FILE: `sources/multimedia/pipewire/test/test-spa-log.c`
- **Purpose:** Verifies `spa_log` interface versioning and topic-aware dispatch (`log/logv` vs `logt/logtv`) plus level filtering.
- **Important symbols/config:** Custom `spa_log_methods` implementations, method table `version` toggling, topic with `has_custom_level`.
- **Dependencies:** `<spa/support/log.h>`, SPA interface macros (`SPA_INTERFACE_INIT`, `spa_interface_call`).
- **Integration role:** Protects backward compatibility for old callers/implementations while validating new topic-level behavior.
- **Risks:** Tests message pointer equality (`fmt`) rather than formatted output; only checks dispatch path, not formatting correctness.
- **Study notes:** Clear demonstration of how SPA interface version gates optional methods without breaking older call sites.

## FILE: `sources/multimedia/pipewire/test/test-spa-node.c`
- **Purpose:** ABI stability checks for node IO structs/enums, commands/events, and method/event/callback vtable layout.
- **Important symbols/config:** x86_64 LP64 size assertions; enum identity checks; `TEST_FUNC` macro validates field offset/index consistency and `*_NUM` counts.
- **Dependencies:** `<spa/node/node.h>`, `<spa/node/io.h>`, `<spa/node/command.h>`, `<spa/node/event.h>`.
- **Integration role:** Protects binary compatibility for SPA node interfaces used by plugins and host components.
- **Risks:** High fragility by design; any struct/vtable change needs coordinated ABI decisioning; mostly architecture-scoped size checks.
- **Study notes:** `TEST_FUNC` pattern is a compact ABI sentinel for function-table ordering regressions.

## FILE: `sources/multimedia/pipewire/test/test-spa-pod.c`
- **Purpose:** Deep verification of SPA POD type ABI, construction, parsing, varargs APIs, static POD layouts, and overflow handling.
- **Important symbols/config:** `pod_abi_sizes`, `pod_init`, `pod_build`, `pod_varargs*`, `pod_parser*`, `pod_static`, `pod_overflow*`; extensive use of `spa_pod_builder_*`, `spa_pod_parser_*`, iteration macros.
- **Dependencies:** SPA POD headers (`pod.h`, `builder.h`, `parser.h`, `vararg.h`, etc.), format/video param headers, debug helpers.
- **Integration role:** Core contract suite for SPA’s typed data container model (formats, params, events/commands), critical to cross-component negotiation.
- **Risks:** Very implementation-coupled (offsets/sizes/state transitions); architecture-conditional ABI path; overflow tests depend on fixed buffer size behaviors.
- **Study notes:** Strong reference for correct POD lifecycle: build -> iterate/validate -> parse -> fixate; also shows callback-driven overflow policy.

## FILE: `sources/multimedia/pipewire/test/test-spa-utils.c`
- **Purpose:** Broad test coverage of SPA utility layer: ABI constants, macros, dict/list/hook/ringbuffer, numeric/string parsing, callback versioning, ANSI constants.
- **Important symbols/config:** `PWTEST_ARG_SIGNAL` abort-expected tests (`utils_strendswith_null_suffix`, `utils_snprintf_abort_neg_size`), locale-sensitive float parsing, callback gating via interface version checks.
- **Dependencies:** multiple SPA utility headers, libc locale/math/process APIs, Valgrind header inclusion.
- **Integration role:** Acts as foundational regression net for low-level helpers heavily reused across SPA/PipeWire.
- **Risks:** Some tests are visual/manual (`utils_ansi`); abort tests rely on harness signal handling; locale dependency can be environment-sensitive.
- **Study notes:** Good place to learn intended strictness of `spa_atoi*/spa_atof/spa_atod` and hook/list semantics including safe removal callbacks.

## FILE: `sources/multimedia/pipewire/test/test-support.c`
- **Purpose:** Validates plugin loader behavior for SPA support modules (negative and positive paths).
- **Important symbols/config:** `pwtest_spa_plugin_try_load_interface` with expected errno checks (`-ENOENT`, `-EINVAL`, `-ENOSYS`), then successful load of `SPA_NAME_SUPPORT_LOG`.
- **Dependencies:** `pwtest.h`, `<spa/support/plugin.h>`, `<spa/support/log.h>`, `<spa/utils/names.h>`.
- **Integration role:** Ensures runtime plugin discovery and interface matching fail/succeed predictably.
- **Risks:** Depends on runtime availability of `"support/libspa-support"` in test environment.
- **Study notes:** Concise contract for loader error taxonomy and cleanup via `pwtest_spa_plugin_destroy`.

## FILE: `sources/multimedia/pipewire/test/test-utils.c`
- **Purpose:** Tests PipeWire utility helpers (`pw_split_walk`, `pw_split_strv`, `pw_strip`, `pw_strv_parse`) and trivial ABI check for `pw_destroy_t`.
- **Important symbols/config:** large table-driven tokenization cases; `INT_MAX` token limit behavior; parsing success/failure for bracketed string vectors.
- **Dependencies:** `<pipewire/utils.h>`, `<spa/utils/string.h>`, `pwtest.h`.
- **Integration role:** Defines expected text parsing behavior used in config/env/path-like string handling.
- **Risks:** Edge behavior tightly specified (delimiter handling, leading/trailing separators); changes may ripple into many callers.
- **Study notes:** `pw_split_walk` and `pw_split_strv` have intentionally different ownership/lifetime and max-token semantics; this file documents both well.

