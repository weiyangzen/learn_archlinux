# Research: sources/security/openssl/test/radix/quic_bindings.c

Source group: `group-027120-daf73cafd93f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/radix/README.md`
- **Purpose:** Defines RADIX as a protocol-agnostic, script-driven, “6D” test framework (multi-stream/client/server/thread now; process/node planned).
- **Important concepts/config:** Layered architecture:
  1. `terp.c` core interpreter
  2. `quic_bindings.c` QUIC environment/state bindings
  3. `quic_ops.c` QUIC helper operations/opcodes
  4. `quic_tests.c` script definitions.
- **Dependencies:** Conceptually depends on QUIC test APIs but aims to keep TERP generic.
- **Integration role:** Serves as design contract for how scripts are generated/executed and why this supersedes `quic_multistream_test`.
- **Risks:** “Future” multi-process/multi-node support is architectural intent only; tests may be written assuming capabilities not yet implemented.
- **Study notes:** Key migration ideas are opcode simplification via `OP_FUNC`, named scripts, dynamic script generation, and buffered child-thread logs for deterministic output.

### `sources/security/openssl/test/radix/main.c`
- **Purpose:** Test harness entrypoint that runs each RADIX script through TERP.
- **Important symbols/config:**  
  - `test_script(int idx)`: per-script lifecycle (`bindings_process_init` → `bindings_adjust_terp_config` → `TERP_run` → `bindings_process_finish`).  
  - `setup_tests()`: parses args, sets default cert/key paths, registers all scripts with `ADD_ALL_TESTS`.
- **Dependencies:** OpenSSL test framework macros (`TEST_*`, `ADD_ALL_TESTS`, `OSSL_NELEM`) and binding-side symbols (`scripts[]`, `bindings_*`).
- **Integration role:** Bridges generic test runner to selected protocol binding implementation.
- **Risks:** Strong implicit coupling: expects binding symbols and global `cert_file`/`key_file` to exist in same translation unit.
- **Study notes:** Defaults are `test/certs/servercert.pem` and `test/certs/serverkey.pem`; CLI args override them.

### `sources/security/openssl/test/radix/quic_bindings.c`
- **Purpose:** QUIC-specific runtime/state layer under TERP (object registry, thread/process management, per-op ticking, reporting).
- **Important symbols/config:**  
  - State structs: `RADIX_OBJ`, `RADIX_PROCESS`, `RADIX_THREAD`.  
  - Global process/thread handles: `radix_process`, thread-local `radix_thread`.  
  - Lifecycle: `bindings_process_init`, `bindings_process_finish`, `RADIX_PROCESS_join_all_threads`, `RADIX_PROCESS_cleanup`.  
  - TERP hooks: `bindings_adjust_terp_config` sets `now_cb` and `per_op_cb`.
- **Dependencies:** OpenSSL internals (`internal/quic_*`, thread/mutex APIs, LHASH/STACK/BIO/SSL utilities).
- **Integration role:** Owns global object namespace and thread-local slot model used by operation helpers in `quic_ops.c`.
- **Risks:**  
  - Concurrency complexity (global mutex + per-thread mutex + thread-local state) can hide races.  
  - Heavy reliance on assertions and test macros; behavior differs between debug/assert-enabled and release-like builds.  
  - Cleanup correctness depends on mandatory `join_all_threads` path.
- **Study notes:** `per_op_cb` calls `SSL_handle_events` on active objects; this is central to nonblocking progress in script spins.

### `sources/security/openssl/test/radix/quic_ops.c`
- **Purpose:** Defines concrete QUIC test helper functions (`DEF_FUNC(...)`) and high-level script macros (`OP_*`).
- **Important symbols/config:**  
  - Context/bootstrap: `ssl_ctx_configure`, ALPN selector, optional keylog callback (`SSLKEYLOGFILE`).  
  - Object creation/acceptance: `hf_new_ssl`, `hf_new_ssl_listener_from`, `hf_accept_conn`, `hf_new_stream`.  
  - I/O/state ops: `hf_write*`, `hf_read*`, `hf_connect_wait`, `hf_shutdown_wait`, `hf_expect_*`.
- **Dependencies:** OpenSSL QUIC/TLS APIs, socket/BIO datagram plumbing, RAND, and binding accessors (`RP()`, `RT()`, `RADIX_PROCESS_*`).
- **Integration role:** This is the opcode surface consumed by `quic_tests.c`; TERP executes these helpers via `OP_FUNC`.
- **Risks (from provided content):**  
  - Several macro definitions look inconsistent/fragile (e.g., `OP_READ_FAIL` uses `name` not passed; `OP_READ_FAIL_WAIT` appears syntactically incomplete; `OP_STREAM_RESET` pushes `flags` not in macro args).  
  - Stack argument order is subtle; helper/macro mismatches can silently mis-pop values.  
  - Uses global static callback test state (`pending_ssl_obj`, flags), which is sensitive to test ordering/threading.
- **Study notes:** `F_SPIN_AGAIN()`-driven helpers are designed for nonblocking progression; understanding spin semantics is essential when adding new ops.

### `sources/security/openssl/test/radix/quic_radix.c`
- **Purpose:** Unity build aggregation file that `#include`s all RADIX QUIC components into one translation unit.
- **Important symbols/config:** Includes in order: `terp.c`, `quic_bindings.c`, `quic_ops.c`, `quic_tests.c`, `main.c`.
- **Dependencies:** Build system compiles this single file; relies on include-order visibility of `static` symbols across included `.c` files.
- **Integration role:** Enables tight coupling without headers for many internal/static symbols.
- **Risks:** Include-order dependency is high; reordering can break symbol visibility assumptions.
- **Study notes:** Explains why `main.c` can call binding/static symbols and access globals defined in other included `.c` files.

### `sources/security/openssl/test/radix/quic_tests.c`
- **Purpose:** Defines scripted test scenarios and registers them in `scripts[]`.
- **Important symbols/config:**  
  - Scripts: `simple_stream`, `simple_conn`, `simple_thread`, `ssl_poll`, `check_cwm`.  
  - Custom helper funcs: `ssl_poll_check`, `check_writeable`.
- **Dependencies:** Consumes macro DSL and helper ops from `quic_ops.c`; relies on TERP generation macros from `terp.c`.
- **Integration role:** Top-layer behavioral coverage for connection setup, streaming, threading, poll semantics, and CWM/writeability behavior.
- **Risks:**  
  - Poll timing assertion path appears suspicious (`if (i == 3 ... )` after loop over `i` in `ssl_poll_check`), may not validate intended blocking-duration case robustly.  
  - Test semantics depend on nonblocking spins and per-op event pumping; flaky behavior possible if timing/event assumptions drift.
- **Study notes:** `scripts[]` is the execution manifest consumed by `main.c` (`ADD_ALL_TESTS`).

### `sources/security/openssl/test/radix/terp.c`
- **Purpose:** Core protocol-agnostic script generator/interpreter (TERP) with stack-based operands and function dispatch.
- **Important symbols/config:**  
  - Data model: `SCRIPT_INFO`, `GEN_CTX`, `GEN_SCRIPT`, `TERP`, `TERP_CONFIG`, `FUNC_CTX`.  
  - Opcodes: `OPK_PUSH_*`, `OPK_FUNC`, `OPK_LABEL`, `OPK_END`.  
  - Control flow helpers: `F_SPIN_AGAIN`, `F_SKIP_REST`; interpreter supports retry by restoring reader/stack checkpoints.  
  - Timeout guard: `TERP_DEFAULT_MAX_EXECUTION_TIME` (3s) unless overridden.
- **Dependencies:** OpenSSL testutil/logging/error stack/time APIs and BIO; callback hooks (`now_cb`, `per_op_cb`) supplied by bindings.
- **Integration role:** Execution engine under all protocol-specific layers; enforces deterministic script execution model and debug output.
- **Risks:**  
  - One malformed op or push/pop size mismatch can corrupt stack interpretation.  
  - Spin loops rely on callback-driven progress and deadline; can fail as timeout if per-op side effects stall.  
  - Heavy macro use obscures type/arity mismatches until runtime.
- **Study notes:** Dynamic generation (`script_gen_*`) + runtime printed disassembly is key for debugging large procedural scripts.

