# Research: sources/base-system/systemd/src/libsystemd/sd-json/test-json.c

Source group: `group-008711-7bb70b72b52f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-json/test-json.c`

**Purpose**
- Comprehensive unit/integration test suite for `libsystemd` JSON layer (`sd-json`): tokenizer, parser, variant model, formatting, builders, dispatchers, type adapters, and edge/error behavior.
- Verifies both semantic correctness (round-trip/equality/type coercions) and API contract details (ownership flags, strict/relaxed parsing modes, sensitive data handling, source metadata propagation).

**Important symbols / configuration**
- Core helpers:
- `test_tokenizer_one()` validates token stream + decoded values from `json_tokenize()`.
- `test_variant_one()` exercises parse/format/reparse cycles, sensitive formatting, pretty/color output.
- `test_callback()` used by callback-based object building macros.
- `prepare_nested_json()` creates deep nesting payloads for depth-limit tests.
- Major test groups (`TEST(...)`):
- Build/normalize/equality: `build`, `json_buildo`, `normalize`, `json_variant_merge_objectb`, `json_variant_compare`.
- Parse modes: `json_parse_file_*`, `parse_fd`, `parse_depth`, `parse_continue`, `must_be`.
- Variant operations: `set_field`, `bisect`, `json_array_append_*`, `json_sensitive`, `float`, `variant`, `tokenizer`.
- Dispatcher/type adapters: integers, enum (`JSON_DISPATCH_ENUM_DEFINE`), double, nullable strings, `PidRef`, `dev_t`, fd info, unit names, access mode, job IDs, IPv4/IPv6.
- Test harness entry: `DEFINE_TEST_MAIN(LOG_DEBUG)`.
- Key flags exercised:
- Parse flags like `SD_JSON_PARSE_SENSITIVE`, `SD_JSON_PARSE_SEEK0`, `SD_JSON_PARSE_REOPEN_FD`, `SD_JSON_PARSE_DONATE_FD`, `SD_JSON_PARSE_MUST_BE_OBJECT/ARRAY`.
- Format flags like `SD_JSON_FORMAT_PRETTY`, `SD_JSON_FORMAT_COLOR`, `SD_JSON_FORMAT_CENSOR_SENSITIVE`, `SD_JSON_FORMAT_SOURCE`.
- Dispatch flags like `SD_JSON_STRICT`, `SD_JSON_RELAX`, `SD_JSON_NULLABLE`, `SD_JSON_REFUSE_NULL`, `SD_JSON_ALLOW_EXTENSIONS`.

**Dependencies**
- Public API: `sd-json.h`.
- Internal/systemd utilities: allocation/cleanup helpers, iovec/set/ordered-set, file/fd IO helpers, pidref, string-table, testing macros.
- Platform interfaces: sockets, `dev_t` major/minor, `mode_t`, PID/process context, endian/network address structs.

**Integration role**
- Serves as regression safety net for `sd-json` consumers across systemd components.
- Validates behavior of convenience macros/builders and dispatch adapters that convert JSON into typed C structures.
- Ensures ABI-level expectations around error codes (`-EINVAL`, `-ENODATA`, `-ELNRNG`, etc.) and fd ownership semantics remain stable.

**Risks / fragility**
- Environment-sensitive tests (`/dev/sda`, `/sys/...`, pidfd support) are guarded but can vary by runtime/container/kernel capability.
- Floating-point checks use tolerance and special-value mapping (`NaN/Inf -> null` in JSON build path), which can be subtle across libc/platforms.
- Large monolithic file: broad coverage but harder maintainability and test isolation; failures may be noisy to localize quickly.
- Some behavior depends on normalization/sorting assumptions and duplicate-handling rules that callers might misinterpret without docs.

**Study notes**
- Good reference for intended semantics of ambiguous areas:
- Numeric duality (`unsigned` vs `integer` vs `real`) and zero canonical equivalence checks.
- Dispatch strictness/nullability matrix and extension handling.
- FD parsing ownership contract (`REOPEN_FD` vs `DONATE_FD`).
- Sensitive-data propagation and censoring behavior.
- If extending `sd-json`, add tests here first; mimic existing pattern: build variant, assert structural/type properties, round-trip parse/format, then assert exact error code for negative paths.

