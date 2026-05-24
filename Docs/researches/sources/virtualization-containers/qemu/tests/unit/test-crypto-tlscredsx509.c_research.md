# Research: sources/virtualization-containers/qemu/tests/unit/test-crypto-tlscredsx509.c

Source group: `group-036994-6b5e8563ad07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/unit/test-crypto-tlscredsx509.c`
- **Purpose:** Unit-tests X.509 TLS credential *sanity checks* at credential creation time (`QCryptoTLSCredsX509`), not full peer-session validation.
- **Important symbols/configuration:** `test_tls_creds_create()`, `test_tls_creds()`, `TLS_ROOT_REQ`, `TLS_CERT_REQ`, `TLS_TEST_REG`; fixed dirs `WORKDIR`, `CERT_DIR`; `verify-peer=yes`, `sanity-check=yes`; `GNUTLS_FORCE_FIPS_MODE=2`.
- **Dependencies:** QOM/object model, QAPI `Error`, glib test framework, GnuTLS-backed helper macros/functions from `crypto-tls-x509-helpers.h`.
- **Integration role:** Guards admin-facing cert/key misconfiguration detection quality before runtime connection attempts; validates CA/cert usage bits, EKU, validity windows, and chain handling.
- **Risks:** Heavy macro-driven matrix is hard to maintain; filesystem/link-based fixture setup can be brittle on unusual filesystems; correctness depends on helper macro semantics not visible here.
- **Study notes:** Distinguish expected-fail create-time checks from later handshake-time checks (covered by tlssession tests). Chain tests include incomplete/unsorted/invalid-intermediate behavior.

---

### `sources/virtualization-containers/qemu/tests/unit/test-crypto-tlssession.c`
- **Purpose:** Tests full TLS session handshake + credential verification for PSK and X.509 modes.
- **Important symbols/configuration:** `testWrite`/`testRead` callbacks returning `QCRYPTO_TLS_SESSION_ERR_BLOCK`; socketpair nonblocking handshake loop; `test_tls_creds_psk_create()`, `test_tls_creds_x509_create()` (`sanity-check=no`); `TEST_SESS_REG`, `TEST_SESS_REG_EXT`; ACL via `QAuthZList` wildcard rules; hostname/SAN matching cases.
- **Dependencies:** TLS creds/session APIs, PSK/X509 helper generators, QAuthZ list, QOM, sockets utilities.
- **Integration role:** Verifies peer cert acceptance/rejection logic after handshake, including hostname verification, SAN-vs-CN behavior, wildcard ACL authorization, and CA mismatch behavior.
- **Risks:** Single-threaded handshake loop relies on nonblocking behavior; ACL glob semantics can be subtle; if GnuTLS behavior changes, expectations may drift.
- **Study notes:** This file intentionally bypasses credential sanity checks to isolate session-stage validation behavior.

---

### `sources/virtualization-containers/qemu/tests/unit/test-cutils.c`
- **Purpose:** Exhaustive contract tests for numeric/string parsing and formatting helpers in `qemu/cutils.h`.
- **Important symbols/configuration:** Large families for `parse_uint`, `qemu_strto*` (`int`, `long`, `int64`, `uint64`, `double`, finite variants), `qemu_strtosz*`, `freq_to_str`, `size_to_str`, `iec_binary_prefix`, `si_prefix`, and `qemu_hexdump` alignment regression.
- **Dependencies:** glib tests/assertions, libc limits/constants, `qemu/units.h`, floating-point behavior (`math.h`).
- **Integration role:** Defines error-priority semantics (`EINVAL` vs `ERANGE`), endptr behavior, wrap/overflow behavior, suffix parsing, and full-parse vs partial-parse guarantees used across CLI/QMP/block option parsing.
- **Risks:** Very large test surface is costly to refactor; architecture-width conditionals (`LONG_MAX == INT_MAX`) can hide platform-specific issues; floating-point rounding expectations may be toolchain-sensitive.
- **Study notes:** Key policy points: unsigned parsers may accept negative textual input as wrap in some APIs; “full parse” helpers intentionally reject trailing junk even if prefix parsed.

---

### `sources/virtualization-containers/qemu/tests/unit/test-div128.c`
- **Purpose:** Validates `divu128` and `divs128` 128-by-64 division helpers (quotient in hi/lo pair + remainder).
- **Important symbols/configuration:** `test_data_unsigned`, `test_data_signed` tables; `test_divu128()`, `test_divs128()` mutate temporary copies and assert `low/high/remainder`.
- **Dependencies:** `qemu/host-utils.h` division primitives, glib test harness.
- **Integration role:** Protects arithmetic correctness for emulation/math paths that require manual wide division without relying on compiler native 128-bit division behavior.
- **Risks:** Table-driven tests are only as complete as vectors; no explicit divide-by-zero coverage shown.
- **Study notes:** Includes normalization-sensitive cases (divisor MSB set) and signed sign/remainder expectations for mixed-sign operands.

---

### `sources/virtualization-containers/qemu/tests/unit/test-error-report.c`
- **Purpose:** Tests error/warn/info reporting formatting and behavior.
- **Important symbols/configuration:** `error_init("test-error-report")`; subprocess-trap pattern with `g_test_subprocess()`; checks for location prefixes (`loc_set_file`), glib logging bridge (`g_message`), `_once` suppression, and `message_with_timestamp`.
- **Dependencies:** `qemu/error-report.h`, `qapi/error.h`, glib subprocess capture.
- **Integration role:** Ensures stable diagnostics formatting and de-duplication behavior used by user-visible logging paths.
- **Risks:** Pattern matching on stderr can be sensitive to formatting changes/localization nuances.
- **Study notes:** Timestamp tests intentionally wildcard date/time fields and only enforce prefix structure.

---

### `sources/virtualization-containers/qemu/tests/unit/test-fifo.c`
- **Purpose:** Tests `Fifo8` ring-buffer behavior, including wrap-around and pointer-based bulk APIs.
- **Important symbols/configuration:** `fifo8_create/destroy`, `push`, `pop`, `peek`, `push_all`, `pop_buf`, `peek_buf`, `pop_bufptr`, `peek_bufptr`, `fifo8_num_used`; diagram comments map expected head/tail movement.
- **Dependencies:** `qemu/fifo8.h`, migration VMState headers (declared extern symbols), glib tests.
- **Integration role:** Protects byte-queue semantics used in device models and data paths that rely on deterministic FIFO behavior.
- **Risks:** Pointer-returning APIs (`*_bufptr`) are easy to misuse if caller assumes contiguous coverage beyond returned `count`.
- **Study notes:** Wrap tests specifically verify contiguous-window limits when logical FIFO content spans physical ring boundary.

---

### `sources/virtualization-containers/qemu/tests/unit/test-forward-visitor.c`
- **Purpose:** Verifies `ForwardFieldVisitor` aliasing from one field name to another in QAPI visitors.
- **Important symbols/configuration:** `visit_with_forward()` helper using `visitor_forward_field(v, "dst", "src")`; tests for scalar, struct, alternate, list, `any`, plus separate handling for non-pointer-return visitors (`visit_type_size`, `visit_type_number`).
- **Dependencies:** QAPI visitors, QObject/QDict input visitor, keyval parser, generated QAPI test types (`test-qapi-visit.h`).
- **Integration role:** Ensures backward-compatible field aliasing/renaming in CLI/QMP style keyval inputs.
- **Risks:** Alias behavior can silently affect compatibility layers; misuse could mask invalid inputs if not carefully scoped.
- **Study notes:** Explicitly asserts old name access fails through forwarding visitor while new alias succeeds.

---

### `sources/virtualization-containers/qemu/tests/unit/test-hbitmap.c`
- **Purpose:** Comprehensive tests for hierarchical bitmap operations: set/reset/iterate/count/truncate/serialize/query.
- **Important symbols/configuration:** `TestHBitmapData` shadow model; `hbitmap_test_check()` cross-validates iterator vs shadow bits; tests for granularity effects, truncation edge cases, serialization LE handling, `hbitmap_next_zero/dirty`, and `hbitmap_next_dirty_area` with limits.
- **Dependencies:** `qemu/hbitmap.h`, generic bitmap helpers, block layer headers, glib tests.
- **Integration role:** Critical correctness coverage for dirty-bit tracking and bitmap persistence behaviors used in block backup/mirroring/checkpoint workflows.
- **Risks:** Complex helpers can obscure failing root cause; granularity semantics are nontrivial; serialization assumptions depend on explicit endian conversion.
- **Study notes:** Good reference for expected semantics after grow/shrink truncate and for iteration behavior under concurrent-like reset patterns (`iter_and_reset`).

---

### `sources/virtualization-containers/qemu/tests/unit/test-image-locking.c`
- **Purpose:** Validates block image lock-byte protocol derived from `perm`/`shared_perm`.
- **Important symbols/configuration:** `open_image()` with raw driver and `blk_set_perm`; `check_locked_bytes()` probes lock offsets (`100+i`, `200+i`) via `qemu_lock_fd_test`; tests `basic` and failed-perm-change rollback (`set-perm-abort`).
- **Dependencies:** Block backend/core (`block.h`, `block-backend.h`), main loop init, OFD lock support (`qemu_has_ofd_lock`).
- **Integration role:** Ensures safe multi-opener permission compatibility and atomicity of permission updates.
- **Risks:** Locking semantics are host-kernel dependent; test only runs when OFD locks available, so coverage can be skipped in some CI environments.
- **Study notes:** Verifies failed `blk_set_perm` does not leave partial lock-state mutation.

---

### `sources/virtualization-containers/qemu/tests/unit/test-int128.c`
- **Purpose:** Tests core `Int128` arithmetic/comparison/shift primitives.
- **Important symbols/configuration:** `expand16/expand` create patterned 128-bit values from 32-bit vectors; tests for `and/add/sub/neg/nz`, signed comparisons (`le/lt/ge/gt`), arithmetic and logical right shifts (`rshift`, `urshift`) including boundary shift counts.
- **Dependencies:** `qemu/int128.h`, glib tests; compiler attribute handling for `__noclone__`/`noinline` to preserve runtime UB-sensitive shift testing.
- **Integration role:** Protects deterministic software 128-bit behavior across compilers/architectures.
- **Risks:** Patterned expansion gives broad bit-coverage but not full state-space; UB-adjacent shift behavior requires careful compiler constraints.
- **Study notes:** Runtime-only shift tests intentionally avoid compile-time folding and optimizer rewrites.

---

### `sources/virtualization-containers/qemu/tests/unit/test-interval-tree.c`
- **Purpose:** Tests interval-tree insert/remove and overlap iteration APIs.
- **Important symbols/configuration:** global `nodes[]` + `root`; random interval generator `rand_interval`; `interval_tree_iter_first/next` assertions for empty, point, single-range, mixed-range-many scenarios.
- **Dependencies:** `qemu/interval-tree.h`, glib random/test framework.
- **Integration role:** Validates overlap query correctness and ordering properties needed by subsystems indexing address/time ranges.
- **Risks:** Randomized cases can reduce reproducibility if seed handling differs; relies on small fixed node pool.
- **Study notes:** Includes explicit check that first returned match has minimal `start` among matches.

---

### `sources/virtualization-containers/qemu/tests/unit/test-io-channel-buffer.c`
- **Purpose:** Smoke test for in-memory `QIOChannelBuffer` read/write behavior using shared channel test helpers.
- **Important symbols/configuration:** `qio_channel_buffer_new(0)`; `qio_channel_test_run_writer`, manual `buf->offset = 0`, then reader+validate.
- **Dependencies:** `io/channel-buffer.h`, `io-channel-helpers.h`, QOM module init.
- **Integration role:** Basic regression coverage for buffer-backed channel correctness under generic I/O test harness.
- **Risks:** Direct write to internal field (`buf->offset`) couples test to struct internals.
- **Study notes:** Minimal but useful canary for channel helper compatibility.

---

### `sources/virtualization-containers/qemu/tests/unit/test-io-channel-command.c`
- **Purpose:** Tests subprocess-backed I/O channel (`QIOChannelCommand`) in sync and async modes.
- **Important symbols/configuration:** Uses external `socat`; echo test (`socat - -`), FIFO relay test (non-Windows/non-Darwin) via temp dir + `mkfifo`; `qio_channel_test_run_threads(async, src, dst)`; skips when `socat` unavailable.
- **Dependencies:** `io/channel-command.h`, glib fs helpers, QAPI error handling, QOM module init, host tool availability.
- **Integration role:** Verifies command-channel transport behavior and thread-driven read/write correctness across blocking models.
- **Risks:** External dependency (`socat`) makes coverage environment-sensitive; platform guards reduce portability of FIFO path.
- **Study notes:** Good reference for spawning command channels with explicit argv and access flags (`O_WRONLY`, `O_RDONLY`, `O_RDWR`).

