# Research: sources/virtualization-containers/qemu/tests/unit/crypto-tls-x509-helpers.c

Source group: `group-036991-8d6d6f944855`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/unit/check-block-qdict.c`
- **Purpose:** Unit-tests higher-level/block-facing `QDict` helpers: defaults, flatten/crumple transforms, array split/count logic, join semantics, and key-renaming behavior.
- **Important symbols/config:** `qdict_set_default_str`, `qdict_copy_default`, `qdict_flatten`, `qdict_array_split`, `qdict_array_entries`, `qdict_join(overwrite)`, `qdict_crumple`, `qdict_rename_keys`, `QDictRenames`; tests register under `/public/*`.
- **Dependencies:** QEMU QObject/QDict/QList/QNum APIs, `qapi/error.h`, GLib test/assert framework.
- **Integration role:** Protects invariants used by block option parsing/keyval normalization where dotted keys and list-like keys are common.
- **Risks:** Order-dependent rename behavior and flatten/crumple edge cases (empty dict/list preservation, escaping `..`, conflicting scalar vs container keys) are regression-prone.
- **Study notes:** This file is the best executable spec for dotted-key semantics and split-stop conditions for ambiguous array keys (`"1"` plus `"1.x"`).

### `sources/virtualization-containers/qemu/tests/unit/check-json-parser.c`
- **Purpose:** Focused tests for JSON parser error recovery in streaming/message mode, especially lexer recovery after malformed input.
- **Important symbols/config:** `JSONMessageParser`, callback `parse_emit`, helpers `do_parse`, `check_result`, `check_result_error`; tests under `/json-parser/error-recovery/*`.
- **Dependencies:** `qobject/json-parser.h`, `qapi/error.h`, QObject type tags (`QTYPE_*`), GLib tests.
- **Integration role:** Verifies parser can recover and emit later valid values, relevant to QMP-style stream handling.
- **Risks:** Explicitly incomplete coverage (noted in file header): multi-value streams and multi-feed behavior are largely untested here.
- **Study notes:** The `\f` recovery cases document a deliberate lexer design tradeoff: alphabetic starts after recovery are not treated as a new parse.

### `sources/virtualization-containers/qemu/tests/unit/check-qdict.c`
- **Purpose:** Core API tests for `QDict` creation, insertion/replacement, lookup variants, deletion, iteration, and stress behavior.
- **Important symbols/config:** `qdict_new`, `qdict_put_*`, `qdict_get_*`, `qdict_get_try_*`, `qdict_haskey`, `qdict_del`, `qdict_first/qdict_next`; slow stress gated by `g_test_slow()`.
- **Dependencies:** `qobject/qdict.h`, `qnum`, `qstring`, test data file `tests/data/qobject/qdict.txt`.
- **Integration role:** Baseline correctness contract for dictionary behavior used throughout QEMU object and option layers.
- **Risks:** Contains private-structure assumptions (bucket index/hash expectation), so internal refactors can break tests without user-visible regression.
- **Study notes:** Stress test doubles as parser/file-driven key/value corpus validation and delete-cycle robustness check.

### `sources/virtualization-containers/qemu/tests/unit/check-qjson.c`
- **Purpose:** Broad JSON parse/unparse test suite: strings/UTF-8, numbers, literals, interpolation, containers, malformed input, nesting limits, multi-value rejection.
- **Important symbols/config:** `qobject_from_json`, `qobject_to_json`, `qobject_from_jsonf_nofail`, `QLIT_*` equality checks, `mod_utf8_codepoint`, nesting limit expectation `1024`.
- **Dependencies:** QObject family (`qbool/qnum/qstring/qnull/qlit`), unicode helper, `qapi/error.h`, GLib subprocess trap for fatal interpolation tests.
- **Integration role:** Defines accepted JSON dialect nuances (single quotes allowed in this parser path, interpolation support) and round-trip behavior.
- **Risks:** Very strict behavior around invalid UTF-8/noncharacters and float stringification; library/runtime changes can alter expected textual output.
- **Study notes:** This is the main executable spec for QEMU JSON compatibility and canonicalization quirks.

### `sources/virtualization-containers/qemu/tests/unit/check-qlist.c`
- **Purpose:** Basic `QList` API tests: creation, append, type-cast helper, and iteration order.
- **Important symbols/config:** `qlist_new`, `qlist_append`, `qlist_append_int`, `QLIST_FOREACH_ENTRY`, `qlist_entry_obj`.
- **Dependencies:** `qobject/qlist.h`, `qobject/qnum.h`, GLib tests.
- **Integration role:** Validates list container fundamentals used by higher-level QObject transformations.
- **Risks:** Minimal coverage; does not deeply test mutation during iteration or complex ownership cases.
- **Study notes:** Confirms append preserves order and typed extraction via `qobject_to(QNum, ...)`.

### `sources/virtualization-containers/qemu/tests/unit/check-qlit.c`
- **Purpose:** Tests literal-object helpers that map between static `QLitObject` descriptions and dynamic `QObject`.
- **Important symbols/config:** `QLIT_QDICT`, `QLIT_QLIST`, `qlit_equal_qobject`, `qobject_from_qlit`.
- **Dependencies:** QObject family (`qdict/qlist/qnum/qstring/qbool`), GLib.
- **Integration role:** Supports compact literal fixtures in other tests (notably JSON/QAPI related tests).
- **Risks:** Equality checks depend on exact structure/content; accidental mutation of shared objects can invalidate assumptions.
- **Study notes:** Useful reference for writing concise declarative expected-object fixtures.

### `sources/virtualization-containers/qemu/tests/unit/check-qnull.c`
- **Purpose:** Verifies singleton `QNull` refcount behavior and visitor interactions.
- **Important symbols/config:** global `qnull_`, `qnull()`, `qobject_input_visitor_new`, `qobject_output_visitor_new`, `visit_type_null`.
- **Dependencies:** QObject null API, QAPI visitors, `qapi/error.h`.
- **Integration role:** Guards singleton semantics and conversion through visitor pipelines.
- **Risks:** Deliberate layering violations (`qnull_` internals) increase fragility against encapsulation changes.
- **Study notes:** Demonstrates expected ownership/refcount transfers around null handling in visitors.

### `sources/virtualization-containers/qemu/tests/unit/check-qnum.c`
- **Purpose:** Tests numeric object creation, kind tagging, typed extraction, cast behavior, and string conversion.
- **Important symbols/config:** `qnum_from_int/uint/double`, `qnum_get_try_int/uint`, `qnum_get_double`, `qnum_to_string`, internal `QNUM_*` kind checks.
- **Dependencies:** `qobject/qnum.h`, GLib.
- **Integration role:** Defines numeric semantics used by JSON/object parsing and option systems.
- **Risks:** Floating-point textual expectations are platform/libc sensitive; strict string checks can be brittle.
- **Study notes:** Captures intended rejection of invalid cross-kind conversions (e.g., negative to unsigned).

### `sources/virtualization-containers/qemu/tests/unit/check-qobject.c`
- **Purpose:** Tests `qobject_is_equal()` semantics across null/number/bool/string/list/dict and mixed-type comparisons.
- **Important symbols/config:** helper `do_test_equality`, macros `check_equal/check_unequal`, NaN-specific behavior checks, container clone comparisons.
- **Dependencies:** QObject subtype APIs, `math.h` (`NAN`), GLib auto cleanup and asserts.
- **Integration role:** Encodes equality contract used by tests and potentially by object comparison logic.
- **Risks:** Equality is intentionally not full equivalence relation (NaN reflexivity fails); misuse outside intended domain is dangerous.
- **Study notes:** Important nuance: integer `0u` and `0` compare equal, but doubles never equal integers.

### `sources/virtualization-containers/qemu/tests/unit/check-qom-interface.c`
- **Purpose:** Validates QOM interface implementation lookup through direct and inherited concrete types.
- **Important symbols/config:** `TypeInfo` for interface and impl classes, `INTERFACE_CHECK`, `TEST_IF_GET_CLASS`, `module_call_init(MODULE_INIT_QOM)`.
- **Dependencies:** QOM object/type system, module init infrastructure, GLib tests.
- **Integration role:** Ensures interface vtable/class data are accessible via inheritance chain.
- **Risks:** Relies on correct registration/init ordering; missing module init would silently invalidate assumptions.
- **Study notes:** Clear minimal pattern for defining and testing a custom QOM interface.

### `sources/virtualization-containers/qemu/tests/unit/check-qom-proplist.c`
- **Purpose:** Extensive QOM property lifecycle tests: property creation/set/get, enum parsing, iterator behavior, user-creatable objects, partial path resolution, and complex child/link teardown.
- **Important symbols/config:** `TYPE_DUMMY*` classes, property add/get/set APIs, `object_new_with_props`, `user_creatable_add_type`, `keyval_parse`, `object_property_iter_*`, `object_resolve_path`.
- **Dependencies:** QOM, QAPI visitors, keyval/config/opts infra, module init, GLib.
- **Integration role:** Exercises integration between QOM properties and command-line/QMP-style object creation flows.
- **Risks:** Complex finalize/unparent interactions (`DummyDev/Bus/Backend`) target mutation-during-iteration hazards; easy regression area.
- **Study notes:** Valuable reference for safe property deletion order and object path ambiguity behavior.

### `sources/virtualization-containers/qemu/tests/unit/check-qstring.c`
- **Purpose:** Basic `QString` API validation: create, retrieve, substring creation, and safe cast.
- **Important symbols/config:** `qstring_from_str`, `qstring_get_str`, `qstring_from_substr`, `qobject_to(QString, ...)`.
- **Dependencies:** `qobject/qstring.h`, GLib tests.
- **Integration role:** Sanity checks for string object behavior used everywhere in QObject/JSON paths.
- **Risks:** Very narrow coverage; does not test escaping/encoding (handled elsewhere).
- **Study notes:** `qstring_from_substr("virtualization", 3, 10)` expected `"tualiza"` documents index semantics.

### `sources/virtualization-containers/qemu/tests/unit/crypto-tls-psk-helpers.c`
- **Purpose:** Test helper to create/delete PSK credential files with deterministic identities/keys.
- **Important symbols/config:** `test_tls_psk_init`, `test_tls_psk_init_alt`, `test_tls_psk_cleanup`; fixed usernames/hex keys.
- **Dependencies:** GLib file IO, POSIX `unlink`, socket header include for platform compat.
- **Integration role:** Shared fixture prep for TLS PSK unit tests.
- **Risks:** Hardcoded secrets are intentionally test-only; unsafe pattern for production.
- **Study notes:** Two init variants are for positive/negative auth scenarios without runtime key generation.

### `sources/virtualization-containers/qemu/tests/unit/crypto-tls-psk-helpers.h`
- **Purpose:** Public declarations for PSK test helper utilities.
- **Important symbols/config:** `test_tls_psk_init*`, `test_tls_psk_cleanup`; includes `<gnutls/gnutls.h>`.
- **Dependencies:** GnuTLS headers.
- **Integration role:** Shared API boundary consumed by TLS session/channel tests.
- **Risks:** Header exposes no error-return API; helpers abort/assume test-fatal behavior.
- **Study notes:** Naming uses `keyfile`/`pskfile` interchangeably; call sites should treat as plaintext `user:key` file.

### `sources/virtualization-containers/qemu/tests/unit/crypto-tls-x509-helpers.c`
- **Purpose:** Heavyweight TLS X.509 test fixture generator: key init, cert generation/signing, extension encoding, chain writing, cleanup.
- **Important symbols/config:** global `privkey`, static ASN.1 tree `pkix_asn1`, `test_tls_generate_cert`, `QCryptoTLSTestCertReq` handling for constraints/usage/purpose/SAN/time windows.
- **Dependencies:** GnuTLS X.509 APIs, libtasn1, QEMU crypto init, sockets (`getaddrinfo` for IP SAN), included `pkix_asn1_tab.c.inc`.
- **Integration role:** Central certificate fabrication backend for TLS credentials/session tests.
- **Risks:** Uses static private key and simplistic cert generation; many hard abort paths; global state means order/scope sensitivity in parallel contexts.
- **Study notes:** Workarounds for GnuTLS extension criticality behavior are key: several extensions are ASN.1-encoded manually then injected by OID.

### `sources/virtualization-containers/qemu/tests/unit/crypto-tls-x509-helpers.h`
- **Purpose:** Declares X.509 test cert request schema, helper APIs, and convenience macros for common cert patterns.
- **Important symbols/config:** `QCryptoTLSTestCertReq` fields (identity, constraints, usages, validity offsets), `TLS_*_REQ*` macros, client name constants.
- **Dependencies:** GnuTLS headers and macro-time `WORKDIR` expectation from including tests.
- **Integration role:** Declarative interface used by TLS tests to generate cert topologies quickly.
- **Risks:** Macro-generated statics can obscure lifetime/scope and rely on caller environment (`WORKDIR`).
- **Study notes:** `*_SIMPLE_*` macros are the fastest entry point for typical CA/server/client fixture creation.

### `sources/virtualization-containers/qemu/tests/unit/io-channel-helpers.c`
- **Purpose:** Generic data-plane test harness for `QIOChannel` pairs with threaded read/write and iovec payload validation.
- **Important symbols/config:** `QIOChannelTest` struct, `qio_channel_test_new`, `qio_channel_test_run_threads`, `qio_channel_test_validate`; payload is 1MB across 250 chunks (`CHUNK_LEN 4194`).
- **Dependencies:** QIO channel API, GLib threads, `qemu/iov.h`, QAPI error.
- **Integration role:** Reused by channel-specific tests (socket/file/command/buffer/tls) to verify full-duplex or one-way transfer correctness.
- **Risks:** Assumes blocking and full-transfer semantics from `*_all` APIs; failures are asserted, not recoverable.
- **Study notes:** Patterned input by chunk index helps detect ordering/corruption, not just length mismatches.

### `sources/virtualization-containers/qemu/tests/unit/io-channel-helpers.h`
- **Purpose:** API surface for reusable I/O channel test harness.
- **Important symbols/config:** opaque `QIOChannelTest`, run modes (`threads`, `writer`, `reader`), final validator.
- **Dependencies:** `io/channel.h`.
- **Integration role:** Shared utility header for multiple unit test binaries.
- **Risks:** Lifecycle contract implicit: caller must invoke validate (or manual cleanup) to avoid leaks.
- **Study notes:** Supports both threaded and single-ended runs, useful for tests with external peer logic.

### `sources/virtualization-containers/qemu/tests/unit/iothread.c`
- **Purpose:** Lightweight event-loop thread implementation for unit tests, wrapping `AioContext` and GLib context setup.
- **Important symbols/config:** `IOThread` struct, `iothread_new`, `iothread_join`, internal `iothread_run`, stop via oneshot BH (`aio_bh_schedule_oneshot`).
- **Dependencies:** AIO/main-loop/RCU/thread APIs, GLib `GMainContext/GMainLoop`.
- **Integration role:** Test-only infrastructure for components requiring dedicated I/O thread context.
- **Risks:** Thread init ordering and stop signaling must remain correct; global/current AIO context assumptions can be subtle.
- **Study notes:** The explicit GSource attach is compatibility-driven for older GLib thread-safety behavior.

### `sources/virtualization-containers/qemu/tests/unit/iothread.h`
- **Purpose:** Public interface for test `IOThread` helper.
- **Important symbols/config:** constructor/join/accessor declarations.
- **Dependencies:** `qemu/aio.h`, `qemu/thread.h`.
- **Integration role:** Shared include for unit tests that need background AIO polling thread.
- **Risks:** Minimal API; no explicit cancellation/error interface beyond join.
- **Study notes:** Ownership model is straightforward: `iothread_new()` allocates, `iothread_join()` frees.

### `sources/virtualization-containers/qemu/tests/unit/meson.build`
- **Purpose:** Declares and wires unit test binaries, source/dependency composition, platform/feature gates, env, and timeouts.
- **Important symbols/config:** `tests` map, conditional additions (`have_block`, `have_system`, `gnutls/tasn1`, OS checks), `slow_tests`, `--tap -k` args, suite `unit`.
- **Dependencies:** Meson source sets and QEMU dependency objects (`qom`, `io`, `crypto`, etc.).
- **Integration role:** Central build/test manifest controlling which helpers/files are linked into each unit executable.
- **Risks:** Feature-gated coverage means some tests silently absent depending on host/build options; timeout tuning affects CI flakiness.
- **Study notes:** `testblock` wraps block dep plus `iothread.c`; TLS tests pull `crypto-tls-*-helpers.c` explicitly.

### `sources/virtualization-containers/qemu/tests/unit/pkix_asn1_tab.c.inc`
- **Purpose:** Imported static ASN.1 schema table used for manual DER encoding of certificate extensions in TLS helper code.
- **Important symbols/config:** `pkix_asn1_tab[]` (`asn1_static_node`) containing PKIX structures/OIDs.
- **Dependencies:** libtasn1 consumer (`asn1_array2tree`) in TLS helper.
- **Integration role:** Data-only dependency enabling extension construction not conveniently exposed via higher-level GnuTLS APIs.
- **Risks:** Third-party vendored blob is large and hard to audit; update drift with libtasn1/GnuTLS expectations is possible.
- **Study notes:** Not test logic itself; treat as trusted schema payload.

### `sources/virtualization-containers/qemu/tests/unit/ptimer-test-stubs.c`
- **Purpose:** Provides stubbed runtime pieces needed to unit-test ptimer logic outside full system emulation.
- **Important symbols/config:** stub `QEMUBH`, `main_loop_tlg`, fake clock `ptimer_test_time_ns`, timer list operations (`timer_mod/del`), `qtest_allowed`, `use_icount`.
- **Dependencies:** main-loop headers, replay/vmstate symbol placeholders, `ptimer-test.h`.
- **Integration role:** Simulates timer backend/clock semantics consumed by `ptimer-test.c`.
- **Risks:** Simplified timer queue behavior may diverge from production scheduler details; can hide ordering bugs.
- **Study notes:** This is intentionally a deterministic harness, not a full fidelity timer subsystem.

### `sources/virtualization-containers/qemu/tests/unit/ptimer-test.c`
- **Purpose:** Exhaustive behavior tests for ptimer policies across one-shot/periodic modes, dynamic changes, zero-period/delta/load handling, high-frequency edge cases.
- **Important symbols/config:** global `triggered`, synthetic `qemu_clock_step`, many `check_*` test functions parameterized by policy bitmasks, combinatorial policy registration.
- **Dependencies:** `hw/core/ptimer.h`, stubbed timer infrastructure in `ptimer-test-stubs.c`, GLib data-driven tests.
- **Integration role:** Defines expected semantics of legacy and new ptimer policy flags.
- **Risks:** Combinatorial breadth can still miss incompatible flag interactions; relies on stub clock model correctness.
- **Study notes:** Best source for understanding semantics of flags like `NO_IMMEDIATE_TRIGGER`, `NO_COUNTER_ROUND_DOWN`, `WRAP_AFTER_ONE_PERIOD`.

### `sources/virtualization-containers/qemu/tests/unit/ptimer-test.h`
- **Purpose:** Shared declarations between ptimer test and stubs.
- **Important symbols/config:** extern `qtest_allowed`, extern fake clock value, local `QEMUTimerList` shape.
- **Dependencies:** expects timer types from included QEMU headers in consumers.
- **Integration role:** Minimal glue header for test-only timer harness.
- **Risks:** Duplicated/partial struct declarations can break if core timer internals change.
- **Study notes:** Keep synchronized with assumptions in `ptimer-test-stubs.c`.

### `sources/virtualization-containers/qemu/tests/unit/rcutorture.c`
- **Purpose:** User-level RCU stress/perf program with both CLI mode and GTest mode.
- **Important symbols/config:** modes `rperf/uperf/perf/stress`, control flag `goflag`, reader/updater thread functions, stress pipeline `RCU_STRESS_PIPE_LEN`, `n_mberror` checks.
- **Dependencies:** QEMU atomic/RCU/thread APIs, GLib sleep/test API.
- **Integration role:** Validates RCU synchronization and measures throughput/latency under contention.
- **Risks:** Global mutable counters/flags and timing-based behavior can be noisy; asserts in gtest stress are strict and environment-sensitive.
- **Study notes:** Stress updater intentionally cycles through object slots to expose stale-read distribution and ordering violations.

### `sources/virtualization-containers/qemu/tests/unit/socket-helpers.c`
- **Purpose:** Runtime capability probes for IPv4/IPv6 and AF_UNIX usability by performing real bind/connect/accept flow.
- **Important symbols/config:** internal `socket_can_bind_connect`, exported `socket_check_protocol_support`, `socket_check_afunix_support`; maps resolver errors to `EADDRNOTAVAIL`.
- **Dependencies:** POSIX sockets, `qemu/sockets.h`, `qemu_set_blocking`, `qapi/error.h`.
- **Integration role:** Allows network tests to conditionally skip/branch based on host networking support.
- **Risks:** Environment-dependent (namespace/container/firewall/kernel config), so failures may indicate host constraints rather than code bugs.
- **Study notes:** Uses loopback literal addresses (`127.0.0.1`, `::1`) to avoid DNS variability.

### `sources/virtualization-containers/qemu/tests/unit/socket-helpers.h`
- **Purpose:** Declarations for socket capability helper functions.
- **Important symbols/config:** protocol support and AF_UNIX probe APIs with documented out-params.
- **Dependencies:** standard bool types via includers; no heavy headers.
- **Integration role:** Shared small utility API across socket-related unit tests.
- **Risks:** Caller must handle `-1` fatal probe result distinctly from “feature unavailable”.
- **Study notes:** API is intentionally boolean-capability oriented, not detailed diagnostics.

