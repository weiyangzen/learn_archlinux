# Research: sources/base-system/zstd/tests/regression/results.csv

Source group: `group-009632-950344e390dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/tests/regression/.gitignore`
- **Purpose:** Ignore generated regression artifacts (`data-cache`, `cache`, `test`).
- **Integration role:** Keeps local test runs from polluting git state.
- **Risk:** If output filenames change, new artifacts may start appearing in diffs.

### `sources/base-system/zstd/tests/regression/Makefile`
- **Purpose:** Builds the regression runner and static deps for this test suite.
- **Important config/symbols:** `CURL_CFLAGS/LDFLAGS` via `curl-config`, `ZSTD_CPPFLAGS` include paths, `libzstd.a-mt` target, `test` executable target.
- **Dependencies:** zstd library sources (`../../lib`), program utilities (`../../programs/util.c`), curl, pthread.
- **Integration role:** Reproducible local build path used by CI/manual baseline regeneration.
- **Risks:** `clean` calls `make -C ../../lib clean` (broad cleanup side effects); requires curl dev tooling present.

### `sources/base-system/zstd/tests/regression/README.md`
- **Purpose:** Operational doc for nightly regression workflow and `results.csv` refresh.
- **Important config:** Canonical run command uses `--cache`, `--zstd`, `--output`.
- **Integration role:** Human procedure for handling expected compression-ratio drift.
- **Risk:** Process relies on manual judgment for diff acceptance.

### `sources/base-system/zstd/tests/regression/config.c`
- **Purpose:** Defines the full matrix of compression configurations and parameter translation logic.
- **Important symbols/config:** Macro generators `FAST_LEVEL`, `LEVEL`, `ROW_LEVEL`; global config list `g_configs`; helpers `config_skip_data`, `config_get_level`, `config_get_zstd_params`.
- **Dependencies:** `levels.h` expansion list; zstd static API parameters (`ZSTD_c*`, `ZSTD_parameters`).
- **Integration role:** Central source of test coverage breadth (levels, dict modes, row-match toggles, long-distance, MT, explicit params).
- **Risks:** Macro-heavy expansion is easy to mis-edit; default switch in `config_get_zstd_params` silently ignores unhandled params, so new parameter types may not affect derived `ZSTD_parameters`.
- **Study notes:** `CONFIG_NO_LEVEL` fallback to level 3 is a key behavior in advanced-parameter flows.

### `sources/base-system/zstd/tests/regression/config.h`
- **Purpose:** Public contract for compression config objects and config utility APIs.
- **Important symbols:** `config_t`, `param_value_t`, `param_values_t`, `CONFIG_NO_LEVEL`, `configs`.
- **Dependencies:** `zstd.h` with `ZSTD_STATIC_LINKING_ONLY`, `data.h`.
- **Integration role:** Connects config definitions to method execution and skip logic.
- **Risk:** API exposes multiple boolean flags with interaction complexity (`use_dictionary`, `no_pledged_src_size`, `advanced_api_only`).

### `sources/base-system/zstd/tests/regression/data.c`
- **Purpose:** Declares datasets, downloads/cache management, buffer loading, and stamp validation.
- **Important symbols/config:** dataset globals (`silesia`, `github`, tar variants), `data_init/data_finish`, stamp hash mechanism (`STAMP`), curl pipeline callbacks.
- **Dependencies:** libcurl, zstd CLI via `popen` (`zstd -d...`), tar, xxhash, zstd util/mem helpers.
- **Integration role:** Ensures deterministic test inputs and dictionary assets are present before executing compression methods.
- **Risks:** 
  - Shell command construction via `popen` can break with quote-containing paths.
  - Cleanup/memory ownership is weak (`data_buffers_free()` only frees outer array; per-buffer payloads are not released).
  - Partial download/extract failure handling depends on external tool exit paths.
- **Study notes:** Stamp intentionally ignores source URL and keys cache validity to logical dataset definition/hash/type.

### `sources/base-system/zstd/tests/regression/data.h`
- **Purpose:** Defines dataset/resource/buffer types and lifecycle APIs.
- **Important symbols:** `data_t`, `data_resource_t`, `data_type_t`, `data_buffer_t`, `data_buffers_t`, global `data`.
- **Dependencies:** stdint/stddef only at interface level.
- **Integration role:** Shared data abstraction used by configs/methods/test runner.
- **Risk:** Ownership semantics are implicit; callers can leak if not careful.

### `sources/base-system/zstd/tests/regression/levels.h`
- **Purpose:** Single source of level coverage list, consumed by macro expansion in `config.c`.
- **Important config:** Selected fast/regular levels plus `ROW_LEVEL` variants to force row-hash behavior.
- **Dependencies:** Requires `LEVEL`, `FAST_LEVEL`, `ROW_LEVEL` macros pre-defined.
- **Integration role:** Controls breadth/shape of the regression matrix.
- **Risk:** Any level list change directly changes expected `results.csv` baseline.

### `sources/base-system/zstd/tests/regression/method.c`
- **Purpose:** Implements all compression execution methods (simple API, CCtx, CLI, advanced one-pass/streaming, old streaming variants).
- **Important symbols:** `method_t` instances, `methods` list, `method_set_zstdcli`, `buffer_state_t`, `advanced_config`, `old_streaming_compress_internal`.
- **Dependencies:** zstd static API (multiple generations), data/config/result modules, external zstd CLI for `cli`.
- **Integration role:** Encodes behavior differences across APIs to catch ratio regressions and API-specific divergences.
- **Risks:**
  - **Likely bug:** `advanced_one_pass_small_out` method is wired to `advanced_one_pass_compress` instead of `advanced_one_pass_compress_small_output`.
  - Significant memory leaks in state teardown (buffers/dictionary allocations not freed in `buffer_state_destroy`).
  - CLI command string composition is fragile to path quoting/length (`1024` limit).
- **Study notes:** Skip policy is method-specific (e.g., directory/file constraints, advanced-only configs), so row coverage depends on both config and method.

### `sources/base-system/zstd/tests/regression/method.h`
- **Purpose:** Method interface definition and global method registry declaration.
- **Important symbols:** `method_state_t`, `method_t`, `methods`, `method_set_zstdcli`.
- **Dependencies:** `data.h`, `config.h`, `result.h`.
- **Integration role:** Contract enabling test runner to iterate methods uniformly.
- **Risk:** Interface relies on caller honoring create/compress/destroy pairing; no guardrails for partial failures.

### `sources/base-system/zstd/tests/regression/result.c`
- **Purpose:** Maps `result_error_t` enum values to printable strings.
- **Important symbols:** `result_get_error_string`.
- **Dependencies:** `result.h`.
- **Integration role:** Human-readable reporting in output CSV/logs for failed tuples.
- **Risk:** Unknown enum values collapse to `"unknown error"` (diagnostic precision loss).

### `sources/base-system/zstd/tests/regression/result.h`
- **Purpose:** Lightweight result type + inline helpers for success/error handling.
- **Important symbols:** `result_t`, `result_error_t`, `result_data_t`, inline creators/accessors.
- **Dependencies:** stddef.
- **Integration role:** Shared status channel between methods and runner.
- **Risk:** `result_get_data()` has no runtime check; caller must enforce `!result_is_error()`.

### `sources/base-system/zstd/tests/regression/results.csv`
- **Purpose:** Golden baseline of total compressed sizes per `(Data, Config, Method)` tuple.
- **Important content:** Extremely large matrix spanning all methods, datasets, and config variants.
- **Dependencies:** Produced by `test` runner; consumed by diff checks/CI regression gate.
- **Integration role:** Primary artifact for detecting compression-ratio regressions.
- **Risks:** Large manually-reviewed artifact is error-prone; intentional algorithm changes require disciplined baseline updates.
- **Study notes:** Cross-method differences are expected; mismatches against this file are the core signal.

### `sources/base-system/zstd/tests/regression/test.c`
- **Purpose:** Main regression runner: parse args, init data, execute full matrix, stream CSV output, optional diff.
- **Important symbols/config:** CLI options (`--cache`, `--output`, `--zstd` required; `--config/--data/--method/--diff` optional), `run_all`, `diff_results`, `are_names_bad`.
- **Dependencies:** `getopt_long`, config/data/method/result modules.
- **Integration role:** Orchestrator tying dataset provisioning, method execution, and baseline comparison together.
- **Risks:**
  - Required-option validation depends on option metadata consistency.
  - No per-tuple isolation/retry; one severe data/method issue can abort useful run slices.
- **Study notes:** Name comma-check is a CSV safety guard and also sets column padding width for stable readable output.

