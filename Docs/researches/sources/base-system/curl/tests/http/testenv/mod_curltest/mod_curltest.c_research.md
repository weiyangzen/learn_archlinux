# Research: sources/base-system/curl/tests/http/testenv/mod_curltest/mod_curltest.c

Source group: `group-001391-ba0eb82363f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/tests/http/testenv/mod_curltest/.gitignore`
- **Purpose**: Ignore Apache/APR build artifacts for this test module directory.
- **Important symbols/config**: Single pattern `*.slo` (shared-object compilation intermediates).
- **Dependencies**: Implicitly tied to libtool/Apache module build output naming.
- **Integration role**: Keeps curl testenv working tree clean during local/CI builds of `mod_curltest`.
- **Risks**: Very low; if build tooling emits different artifact names, extra files may still appear.
- **Study notes**: This file is maintenance-only; behavior is entirely in `mod_curltest.c`.

## `sources/base-system/curl/tests/http/testenv/mod_curltest/mod_curltest.c`
- **Purpose**: Apache `httpd` test module providing controllable HTTP behaviors for curl integration tests (echoing bodies, forced errors, delays, protocol gating, TLS env reporting, and rate-limit simulation).
- **Important symbols/config**:
  - `duration_parse(...)`: Parses duration strings (`d`, `h`, `s`, `ms`, `min`, `us`) into APR time units.
  - `status_from_str(...)`: Maps `"timeout"`/`"reset"` to APR status codes.
  - Handlers by `r->handler`:
    - `curltest_echo_handler` (`curltest-echo`): Echo request body; supports `die_after`, `just_die`, `die_after_100`, `read_delay`.
    - `curltest_tweak_handler` (`curltest-tweak`): Highly parameterized responder (`status`, `chunks`, `chunk_size`, `error`, `body_error`, delays, large headers via `x-hd`/`x-hd1`, optional `close`, optional `Content-Length`).
    - `curltest_put_handler` (`curltest-put`): PUT upload consumer with `read_delay`, `chunk_delay`, `max_upload`; returns `Received-Length`, can trigger `413`.
    - `curltest_1_1_required` (`curltest-1_1-required`): Rejects HTTP versions >1.x with `403`.
    - `curltest_sslinfo_handler` (`curltest-sslinfo`): Emits JSON from SSL-related subprocess env vars.
    - `curltest_limit_handler` (`curltest-limit`): Global in-process request limiting; returns `429` + `Retry-After` when exceeded.
  - Global limiter state: `struct curltest_limit_rec limitrec = {0, 5, 0, 2}`.
  - Hook registration: `curltest_hooks()` installs `post_config` + all handlers via `ap_hook_handler`.
  - Module declaration: `AP_DECLARE_MODULE(curltest)`.
- **Dependencies**:
  - APR (`apr_time`, `apr_strings`, `apr_cstr`, mutex/thread primitives, bucket brigades).
  - Apache HTTPD APIs (`request_rec`, filters, hooks, `ap_pass_brigade`, `ap_map_http_request_error`, etc.).
  - Runtime SSL/env exposure depends on server TLS modules populating subprocess env variables.
- **Integration role**:
  - Sits in curl’s `tests/http/testenv` as a controllable origin server component.
  - Enables deterministic test cases for transfer semantics, connection lifecycle, protocol behavior, error mapping, trailers, and timing.
  - Explicitly disables compression paths (`no-brotli`, `no-gzip`, unsetting `Content-Encoding`) to reduce nondeterminism in assertions.
- **Risks / edge cases**:
  - `duration_parse` checks `errno` after `apr_strtoi64` without explicit pre-clear; stale `errno` could misreport parse failure depending on APR semantics.
  - Unbounded/large query parameters (for delays/header sizes/chunk counts) can intentionally cause heavy memory/time use; acceptable for test code but risky if exposed beyond test env.
  - `limitrec` is process-local; rate limiting is not cluster-wide and may vary across multi-process MPM workers.
  - JSON in `curltest_sslinfo_handler` is hand-built without escaping env values (fine for controlled test values; fragile for arbitrary data).
- **Study notes**:
  - This module is designed for fault injection and protocol edge simulation, not production safety.
  - Query-string parsing is strict: unknown args produce `400`, which is useful for test hygiene.
  - Many handlers flush early and optionally close connections to exercise client robustness around partial/abrupt responses.

