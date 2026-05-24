# Research: sources/base-system/glibc/resolv/tst-getaddrinfo-eai-again-timeout.c

Source group: `group-002558-01b203175760`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/resolv/tst-bug18665-tcp.c`
- **Purpose:** Regression test for bug 18665 in `__libc_res_nsend`, focused on TCP behavior and retry/failover paths.
- **Important symbols/config:** `response()`, `test_different_sizes()`, `expected_result()`, globals `initial_address_count`, `subsequent_address_count`, `response_number`, `_res.options` toggles `RES_SNGLKUP`/`RES_SNGLKUPREOP`.
- **Dependencies:** `getaddrinfo`, resolver test harness (`support/resolv_test.h`), locking (`xthread`), addrinfo checker (`check_nss.h`), memstream helpers.
- **Integration role:** Simulates truncation-to-TCP, then a dropped TCP reply on server 1 to verify failover to server 2 with large DNS payload pressure.
- **Risks:** Relies on global mutable `_res` and callback-global counters; order-sensitive and potentially brittle if harness behavior changes.
- **Study notes:** Key scenario is “first query near 2 KiB, second query dropped, third succeeds via alternate server,” repeated across resolver option modes.

## `sources/base-system/glibc/resolv/tst-bug18665.c`
- **Purpose:** UDP-side regression test for bug 18665 buffer handling in resolver send path.
- **Important symbols/config:** `response()` emits moderate first answer set then very large second (`2000` records); `initial_address_count = 126`.
- **Dependencies:** `getaddrinfo`, resolver redirection harness, pthread mutex wrapper.
- **Integration role:** Exercises retry/resizing logic when response size changes sharply between attempts.
- **Risks:** Hard-coded “magic size” assumptions near 2048 bytes; global counter resets are manual and test-order dependent.
- **Study notes:** Same option-matrix as TCP variant (`default`, `RES_SNGLKUP`, `RES_SNGLKUPREOP`).

## `sources/base-system/glibc/resolv/tst-getaddrinfo-eai-again-timeout.c`
- **Purpose:** Verifies `getaddrinfo` returns `EAI_AGAIN` for timeout-like failures (drop and zero-length reply).
- **Important symbols/config:** `response_drop`, `response_zero_len`, `query_host`, `_res.retrans=1`, `_res.retry=1`, callback-invocation flags.
- **Dependencies:** `getaddrinfo`, resolver test harness, check macros.
- **Integration role:** Ensures transient DNS transport/protocol failures map to retryable lookup error.
- **Risks:** Zero-length behavior depends on harness semantics; timeout tuning may still vary runtime characteristics.
- **Study notes:** Covers `AF_INET`, `AF_INET6`, `AF_UNSPEC` for each failure mode.

## `sources/base-system/glibc/resolv/tst-getaddrinfo-eai-again.c`
- **Purpose:** Confirms `EAI_AGAIN` on DNS failure when no usable nameserver is reachable.
- **Important symbols/config:** `support_enter_network_namespace()` to isolate local resolver services.
- **Dependencies:** `support/namespace.h`, `getaddrinfo`, check macros.
- **Integration role:** Baseline network-failure mapping test without synthetic response callback.
- **Risks:** Depends on namespace support in test environment.
- **Study notes:** Same family triplet coverage as timeout variant.

## `sources/base-system/glibc/resolv/tst-inet_addr-binary.c`
- **Purpose:** Ensures `inet_addr` rejects C23-style binary literal text (`"0b101"`).
- **Important symbols/config:** `TEST_COMPARE(inet_addr("0b101"), (in_addr_t)-1)`.
- **Dependencies:** `<arpa/inet.h>`, support check harness.
- **Integration role:** Guards parser compatibility boundary (legacy inet parser should not adopt C23 literal syntax).
- **Risks:** Minimal; single-case regression.
- **Study notes:** Useful sentinel for accidental parser widening.

## `sources/base-system/glibc/resolv/tst-inet_aton_exact.c`
- **Purpose:** Tests internal legacy parser `__inet_aton_exact`.
- **Important symbols/config:** Accepts legacy numeric forms (`octal-like`, hex whole-address), rejects any trailing characters/whitespace/newlines.
- **Dependencies:** `<arpa/inet.h>`, check macros.
- **Integration role:** Tightens exact-consumption contract for internal caller paths.
- **Risks:** Uses non-public symbol (`__inet_aton_exact`), so test is coupled to glibc internals.
- **Study notes:** Distinguishes permissive numeric interpretation from strict trailing-content rejection.

## `sources/base-system/glibc/resolv/tst-inet_ntop.c`
- **Purpose:** Validates `inet_ntop` buffer-size handling and no overrun for IPv4/IPv6 outputs.
- **Important symbols/config:** Boundary lengths (15/16 for IPv4, 22/23 and 39/40 for IPv6), checks `errno==ENOSPC`, sentinel `'x'` bytes.
- **Dependencies:** libc networking headers; legacy `test-skeleton.c`.
- **Integration role:** Memory-safety regression for textual address formatting.
- **Risks:** Uses `s6_addr16/s6_addr32` layout assumptions and legacy harness style.
- **Study notes:** Strong focus on off-by-one correctness and NUL-termination boundaries.

## `sources/base-system/glibc/resolv/tst-inet_pton.c`
- **Purpose:** Broad parser correctness and robustness test for `inet_pton` and internal `__inet_pton_length`.
- **Important symbols/config:** `struct test_case` corpus (handwritten + AFL-enhanced), `run_one_test`, `check_result`, next-to-fault allocations.
- **Dependencies:** `resolv/resolv-internal.h`, `support/next_to_fault.h`, check harness.
- **Integration role:** Cross-validates public and internal parsing APIs over many malformed/edge inputs with fault-adjacent buffers.
- **Risks:** Large manual corpus is maintenance-heavy; expected bytes must stay synchronized with parser behavior.
- **Study notes:** Key distinction: `inet_pton` requires NUL input, `__inet_pton_length` takes explicit length.

## `sources/base-system/glibc/resolv/tst-leaks.c`
- **Purpose:** Leak test around `res_query` initialization/teardown behavior.
- **Important symbols/config:** `mtrace()` enabled before `res_query`.
- **Dependencies:** `<mcheck.h>`, resolver API, legacy `test-skeleton.c`.
- **Integration role:** Ensures resolver-allocated state is cleaned up at process exit.
- **Risks:** Effectiveness depends on external mtrace leak analysis flow.
- **Study notes:** Single-call smoke test, not exhaustive lifecycle fuzzing.

## `sources/base-system/glibc/resolv/tst-leaks2.c`
- **Purpose:** Repeated `res_init` + `gethostbyname` leak/regression test.
- **Important symbols/config:** 20-iteration loop, `TEST_VERIFY_EXIT(res_init()==0)`, `hstrerror(h_errno)` on failure.
- **Dependencies:** resolver + legacy host lookup APIs, `mtrace`, check macros.
- **Integration role:** Stresses repeated resolver reinit/lookup without heap growth leaks.
- **Risks:** Uses deprecated `gethostbyname`; network dependency may affect reliability.
- **Study notes:** Good for lifecycle churn rather than parser correctness.

## `sources/base-system/glibc/resolv/tst-no-libidn2.c`
- **Purpose:** Empty shared-object stub used to disable libidn2 in another test.
- **Important symbols/config:** No code; intentionally blank module payload.
- **Dependencies:** Build/link system behavior.
- **Integration role:** Test fixture for IDN fallback/no-libidn2 scenarios.
- **Risks:** Misuse could hide real linkage issues if used outside intended harness.
- **Study notes:** Treat as infrastructure artifact, not functional test logic.

## `sources/base-system/glibc/resolv/tst-ns_name.c`
- **Purpose:** Data-driven test runner for DNS name conversion/compression functions.
- **Important symbols/config:** `parse_test_case`, `run_test_case`, `base64_to_buffer`; validates `ns_name_unpack`, `ns_name_ntop`, `ns_name_pton`, `ns_name_compress` (no-compress + full-compress pointer case).
- **Dependencies:** resolver name APIs, base64 decoder `b64_pton`, support alloc/file helpers.
- **Integration role:** Central correctness harness for wire-format DNS name handling and round-trip behavior.
- **Risks:** Complex validation branches and large external dataset make debugging failures nontrivial.
- **Study notes:** Includes pointer-table (`dnptrs`) side-effect checks, not just return/data checks.

## `sources/base-system/glibc/resolv/tst-ns_name.data`
- **Purpose:** Corpus for `tst-ns_name.c`; encoded inputs and expected unpack/ntop outputs.
- **Important symbols/config:** Line schema: `INPUT OFFSET UNPACK-RESULT [UNPACK-OUTPUT NTOP-RESULT NTOP-OUTPUT]`; base64 blobs; many AFL-derived cases.
- **Dependencies:** Parser in `tst-ns_name.c`.
- **Integration role:** Drives deterministic regression coverage for malformed, compressed, boundary, and fuzz-mutated names.
- **Risks:** Very large corpus is hard to curate; accidental format drift can invalidate many cases.
- **Study notes:** Contains both hand-crafted semantic cases and fuzz artifacts, useful for differential triage.

## `sources/base-system/glibc/resolv/tst-ns_name_compress.c`
- **Purpose:** Corner-case test for `ns_name_compress` exact-fit behavior (bug 21359).
- **Important symbols/config:** `test_exact_fit(name, length)`, sentinel-byte overwrite check, `NS_MAXCDNAME` long-name boundary.
- **Dependencies:** resolver API, support alloc/check helpers.
- **Integration role:** Protects against off-by-one writes when output exactly fills destination.
- **Risks:** Small scoped test; only compression-size boundary, not broader compression graph behavior.
- **Study notes:** Tests both with and without trailing dot for equivalent encoded length.

## `sources/base-system/glibc/resolv/tst-ns_name_length_uncompressed.c`
- **Purpose:** Validates `__ns_name_length_uncompressed` against a reference implementation and fuzz-like mutations.
- **Important symbols/config:** `reference_length()`, exhaustive first/last-byte sweeps over varying lengths, two-byte patch fuzz loop, `errno == EMSGSIZE` on failure.
- **Dependencies:** internal resolver symbols (`__ns_name_unpack`, `__ns_name_skip`, `__ns_name_length_uncompressed`), next-to-fault allocator, check macros.
- **Integration role:** Consistency and safety guard for uncompressed-name length detection logic.
- **Risks:** Computationally heavy nested loops; can be slow and sensitive to test-time budgets.
- **Study notes:** Strong invariant test: internal fast-path must match composed reference behavior across many malformed inputs.

