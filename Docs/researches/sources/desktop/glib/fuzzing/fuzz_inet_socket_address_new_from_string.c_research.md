# Research: sources/desktop/glib/fuzzing/fuzz_inet_socket_address_new_from_string.c

Source group: `group-009749-7cb518be24bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/fuzzing/README.md`
- **Purpose/role:** Operational guide for GLib fuzz targets under oss-fuzz: adding targets, optional dict/corpus files, and local repro workflow.
- **Key config/deps:** Requires `meson` + `clang`; sanitizer selection via `-Db_sanitize=<address|undefined>`; mentions `UBSAN_OPTIONS=print_stacktrace=1` and `llvm-symbolizer` in `PATH`.
- **Risks/study notes:** Target names are effectively immutable once published; local MSAN repro is unreliable; corpus glob semantics (`*`, `**`, `?`) are central to seed quality.

### `sources/desktop/glib/fuzzing/driver.c`
- **Purpose/role:** Standalone fallback runner that feeds one file into `LLVMFuzzerTestOneInput` when libFuzzer engine is unavailable.
- **Key symbols/deps:** `main()`, external `LLVMFuzzerTestOneInput`; stdlib/stdio/assert.
- **Risks/study notes:** Assertion-heavy (abort-on-error), reads whole file into memory, text-mode `fopen("r")` (platform nuance), no streaming/size caps.

### `sources/desktop/glib/fuzzing/fuzz.h`
- **Purpose/role:** Shared fuzz harness header and logging suppression utility for all targets.
- **Key symbols/deps:** `LLVMFuzzerTestOneInput` declaration; `fuzz_set_logging_func()`; `empty_logging_func()` gated by `FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION`; depends on `gio/gio.h`, `glib/glib.h`.
- **Risks/study notes:** Global log-writer mutation is process-wide; one-time static guard prevents repeated set but can mask useful diagnostics locally.

### `sources/desktop/glib/fuzzing/fuzz_bookmark.c`
- **Purpose/role:** Fuzzes bookmark parser via `g_bookmark_file_load_from_data`.
- **Key symbols/deps:** `GBookmarkFile`; `g_bookmark_file_new/free`; shared logging suppressor.
- **Risks/study notes:** Ignores parse error object, so coverage focuses on crash-safety not semantic correctness.

### `sources/desktop/glib/fuzzing/fuzz_bookmark.corpus`
- **Purpose/role:** Seed corpus declaration for bookmark fuzzing.
- **Key symbols/deps:** Glob `glib/tests/**.xbel`.
- **Risks/study notes:** Good format-aligned seeds; corpus breadth depends on test asset diversity.

### `sources/desktop/glib/fuzzing/fuzz_canonicalize_filename.c`
- **Purpose/role:** Fuzzes `g_canonicalize_filename`.
- **Key symbols/deps:** NUL-terminates input with `g_strndup`; canonical base dir fixed as `"/"`.
- **Risks/study notes:** Drops raw-length semantics intentionally; path behavior may skew Unix-like due fixed root.

### `sources/desktop/glib/fuzzing/fuzz_data_input_stream_read_line.c`
- **Purpose/role:** Exercises line-reading path of `GDataInputStream`.
- **Key symbols/deps:** `g_memory_input_stream_new_from_data`, `g_data_input_stream_read_line`, invariants on `line` and `line_length`.
- **Risks/study notes:** Single read only; asserts may convert recoverable API oddities into crashes in non-fuzz contexts.

### `sources/desktop/glib/fuzzing/fuzz_data_input_stream_read_line_utf8.c`
- **Purpose/role:** UTF-8 variant of line-read fuzzing.
- **Key symbols/deps:** `g_data_input_stream_read_line_utf8`; same stream setup/assert pattern as non-UTF8 variant.
- **Risks/study notes:** Only first line is exercised; useful for UTF-8 decoding edge cases.

### `sources/desktop/glib/fuzzing/fuzz_data_input_stream_read_upto.c`
- **Purpose/role:** Fuzzes delimiter-driven `g_data_input_stream_read_upto`.
- **Key symbols/deps:** Custom split of input into `stop_chars` and stream payload using `|` and embedded NUL logic; optional owned NUL-terminated stop set.
- **Risks/study notes:** Input-shaping logic is complex and itself part of attack surface; good example of multi-argument fuzz input encoding.

### `sources/desktop/glib/fuzzing/fuzz_date_parse.c`
- **Purpose/role:** Fuzzes free-form date parser `g_date_set_parse`.
- **Key symbols/deps:** `GDate`; NUL-terminated duplicate input.
- **Risks/study notes:** Ignores parse validity outcomes; scoped to robustness and memory safety.

### `sources/desktop/glib/fuzzing/fuzz_date_time_new_from_iso8601.c`
- **Purpose/role:** Fuzzes ISO-8601 parse + reformat round path.
- **Key symbols/deps:** `g_date_time_new_from_iso8601`, optional `g_date_time_format_iso8601`, `g_date_time_unref`.
- **Risks/study notes:** Covers parse success and serialization path; no equivalence assertions beyond non-crash.

### `sources/desktop/glib/fuzzing/fuzz_dbus_message.c`
- **Purpose/role:** Fuzzes DBus message blob parsing and serialization.
- **Key symbols/deps:** `g_dbus_message_bytes_needed`, `g_dbus_message_new_from_blob`, `g_dbus_message_to_blob`; capability flags include `UNIX_FD_PASSING`.
- **Risks/study notes:** Early returns reduce deep-path coverage for malformed blobs; good protocol boundary target.

### `sources/desktop/glib/fuzzing/fuzz_dbus_node_info_new_for_xml.c`
- **Purpose/role:** Fuzzes XML introspection parser for DBus node info.
- **Key symbols/deps:** `g_dbus_node_info_new_for_xml`, `GError` consistency assertion `(node==NULL)==(error!=NULL)`.
- **Risks/study notes:** Strong API contract check; useful for parser/error-state invariants.

### `sources/desktop/glib/fuzzing/fuzz_filename_from_uri.c`
- **Purpose/role:** Fuzzes URI-to-filename conversion and error handling.
- **Key symbols/deps:** `g_filename_from_uri`, `GError`, NUL-terminated input.
- **Risks/study notes:** No round-trip check with `to_uri`; focuses on crash and allocator safety.

### `sources/desktop/glib/fuzzing/fuzz_filename_to_uri.c`
- **Purpose/role:** Fuzzes filename-to-URI conversion.
- **Key symbols/deps:** `g_filename_to_uri`, `GError`, NUL-terminated input.
- **Risks/study notes:** Similar scope as inverse target; semantic validity not asserted.

### `sources/desktop/glib/fuzzing/fuzz_get_locale_variants.c`
- **Purpose/role:** Fuzzes locale variant expansion.
- **Key symbols/deps:** `g_get_locale_variants`, `g_strv_contains`; asserts output includes original input.
- **Risks/study notes:** Encodes API guarantee as invariant; good regression sentinel for behavior contract.

### `sources/desktop/glib/fuzzing/fuzz_inet_address_mask_new_from_string.c`
- **Purpose/role:** Fuzzes parsing of network masks and stringification.
- **Key symbols/deps:** `g_inet_address_mask_new_from_string`, `g_inet_address_mask_to_string`.
- **Risks/study notes:** Parse+print path covered; no canonicalization equivalence checks.

### `sources/desktop/glib/fuzzing/fuzz_inet_address_new_from_string.c`
- **Purpose/role:** Fuzzes IP literal parsing and re-stringification.
- **Key symbols/deps:** `g_inet_address_new_from_string`, `g_inet_address_to_string`.
- **Risks/study notes:** Exercises both IPv4/IPv6 parser surface indirectly; no round-trip assertion.

### `sources/desktop/glib/fuzzing/fuzz_inet_socket_address_new_from_string.c`
- **Purpose/role:** Fuzzes socket-address parse with fixed port.
- **Key symbols/deps:** `g_inet_socket_address_new_from_string(..., 1)` then `g_socket_connectable_to_string`.
- **Risks/study notes:** Fixed port narrows variability; still useful for host/address grammar robustness.

### `sources/desktop/glib/fuzzing/fuzz_key.c`
- **Purpose/role:** Fuzzes keyfile parser and selected accessor APIs.
- **Key symbols/deps:** `test_parse()`, `g_key_file_load_from_data`, comment and locale list getters.
- **Risks/study notes:** `flags` parameter is unused in loader call (`G_KEY_FILE_NONE` hardcoded), so intended flag-variant coverage is likely missing.

### `sources/desktop/glib/fuzzing/fuzz_key.corpus`
- **Purpose/role:** Seed corpus for keyfile/desktop-entry inputs.
- **Key symbols/deps:** Globs `glib/tests/**.ini` and `gio/tests/**.desktop`.
- **Risks/study notes:** Good realistic seeds; may bias toward well-formed files unless mutated heavily.

### `sources/desktop/glib/fuzzing/fuzz_markup_escape_text.c`
- **Purpose/role:** Fuzzes text escaping for markup contexts.
- **Key symbols/deps:** `g_markup_escape_text(data, size)`.
- **Risks/study notes:** Direct length-aware API use avoids NUL-termination adapter complexity.

### `sources/desktop/glib/fuzzing/fuzz_network_address_parse.c`
- **Purpose/role:** Fuzzes host/service parse API.
- **Key symbols/deps:** `g_network_address_parse(..., 1, NULL)` then stringify via `g_socket_connectable_to_string`.
- **Risks/study notes:** Default port fixed; semantic correctness not validated.

### `sources/desktop/glib/fuzzing/fuzz_network_address_parse_uri.c`
- **Purpose/role:** Fuzzes URI-based network address parse API.
- **Key symbols/deps:** `g_network_address_parse_uri(..., 1, NULL)` + connectable stringify.
- **Risks/study notes:** Complements non-URI parser; same crash-safety focus.

### `sources/desktop/glib/fuzzing/fuzz_paths.c`
- **Purpose/role:** Fuzzes path utility functions and basic invariants.
- **Key symbols/deps:** `g_path_is_absolute`, `g_path_skip_root`, basename/dirname getters with bounds assertions.
- **Risks/study notes:** Assertions encode pointer/length sanity; useful for boundary arithmetic bugs.

### `sources/desktop/glib/fuzzing/fuzz_resolver.c`
- **Purpose/role:** Fuzzes DNS resource-record parsing from resolver query blobs.
- **Key symbols/deps:** Unix-only `g_resolver_records_from_res_query`; tests multiple RR types including unknown `999`; pulls internal headers `gthreadedresolver*.h`.
- **Risks/study notes:** Private-header coupling is brittle; non-Unix builds skip core logic entirely.

### `sources/desktop/glib/fuzzing/fuzz_special_dirs.c`
- **Purpose/role:** Fuzzes parsing of XDG user-dirs style config content.
- **Key symbols/deps:** Includes private implementation `gutilsprivate.c`; calls `load_user_special_dirs_from_string`; asserts resulting dirs are absolute.
- **Risks/study notes:** Directly compiling private C file is maintenance-sensitive but enables deep internal coverage.

### `sources/desktop/glib/fuzzing/fuzz_string.c`
- **Purpose/role:** Fuzzes `g_string_replace` with tri-part inputs (`init|find|replace`).
- **Key symbols/deps:** `g_strsplit(..., 3)`, length caps (1000 bytes each) to avoid OOM-driven noise.
- **Risks/study notes:** Explicit resource bounding improves signal quality by deprioritizing trivial memory blowups.

### `sources/desktop/glib/fuzzing/fuzz_uri_escape.c`
- **Purpose/role:** Fuzzes URI escape/unescape in both bytes and string forms.
- **Key symbols/deps:** `g_uri_unescape_bytes` ↔ `g_uri_escape_bytes`; `g_uri_unescape_segment` ↔ `g_uri_escape_string`; `GError` path checks.
- **Risks/study notes:** Distinguishes binary `%` decode behavior from string path; good API-pair coverage.

### `sources/desktop/glib/fuzzing/fuzz_uri_parse.c`
- **Purpose/role:** Fuzzes URI parser across multiple flag configurations.
- **Key symbols/deps:** `test_with_flags`; flags include relaxed parsing, non-DNS, auth/password/query/path encoded, scheme normalize.
- **Risks/study notes:** Broad flag matrix increases branch coverage; no equivalence/canonicalization assertions.

### `sources/desktop/glib/fuzzing/fuzz_uri_parse_params.c`
- **Purpose/role:** Fuzzes query-parameter parser with explicit length input.
- **Key symbols/deps:** `g_uri_parse_params(data, size, "&", G_URI_PARAMS_NONE, &error)`; validates error/result exclusivity.
- **Risks/study notes:** Good negative-path handling; separator fixed to `&` only.

### `sources/desktop/glib/fuzzing/fuzz_utf8_normalize.c`
- **Purpose/role:** Differential-style fuzzing for bounded vs NUL-terminated `g_utf8_normalize`.
- **Key symbols/deps:** Builds both `-1` terminated and explicit-length calls; asserts equality or both NULL.
- **Risks/study notes:** Strong oracle for API consistency; potential large allocation from `size+1` is straightforward but unbounded.

### `sources/desktop/glib/fuzzing/fuzz_utf8_validate.c`
- **Purpose/role:** Minimal crash-safety target for UTF-8 validation.
- **Key symbols/deps:** `g_utf8_validate_len((gchar*)data, size, NULL)`.
- **Risks/study notes:** Very low harness complexity; ideal for sanitizer-guided edge exploration.

### `sources/desktop/glib/fuzzing/fuzz_uuid_string_is_valid.c`
- **Purpose/role:** Fuzzes UUID string validator with forced NUL termination.
- **Key symbols/deps:** `g_uuid_string_is_valid`.
- **Risks/study notes:** Boolean result ignored intentionally; robustness-focused, not semantic.

### `sources/desktop/glib/fuzzing/fuzz_variant_binary.c`
- **Purpose/role:** Fuzzes binary `GVariant` decoding and normalization.
- **Key symbols/deps:** `g_variant_new_from_data(G_VARIANT_TYPE_VARIANT, ...)`, `g_variant_get_normal_form`, `g_variant_get_data`.
- **Risks/study notes:** Covers parser + normalization; no type-specific semantic checks.

### `sources/desktop/glib/fuzzing/fuzz_variant_binary_byteswap.c`
- **Purpose/role:** Fuzzes variant byte-order conversion path.
- **Key symbols/deps:** `g_variant_byteswap` after binary parse.
- **Risks/study notes:** Targets endian-handling code paths that are often less exercised.

### `sources/desktop/glib/fuzzing/fuzz_variant_text.c`
- **Purpose/role:** Fuzzes textual variant parser and pretty-printer.
- **Key symbols/deps:** `g_variant_parse` over bounded range (`gdata` to `gdata+size`), then `g_variant_print`.
- **Risks/study notes:** Paired with dictionary file for grammar tokens; good syntax-surface target.

### `sources/desktop/glib/fuzzing/fuzz_variant_text.dict`
- **Purpose/role:** libFuzzer dictionary for `GVariant` text grammar tokens.
- **Key symbols/deps:** Includes punctuation and type/keyword literals (`boolean`, `uint32`, `just`, `nothing`, etc.).
- **Risks/study notes:** Dictionary quality strongly influences parser depth; extend with compound forms if coverage plateaus.

### `sources/desktop/glib/fuzzing/meson.build`
- **Purpose/role:** Build orchestration for all fuzz targets and local fallback tests.
- **Key symbols/deps:** `fuzz_targets` list; deps on `glib/gio/gobject/gmodule` + `test_profile_dep`; conditional `FuzzingEngine` linkage; fallback adds `driver.c`; `-Werror=unused-function`.
- **Integration/risk/study notes:** Central registry for oss-fuzz discovery. Renaming/removing targets can break oss-fuzz continuity. Local `test()` mode only smoke-tests harnesses with `README.md` input, not true fuzzing.

