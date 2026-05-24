# Research: sources/base-system/systemd/src/resolve/test-dns-packet-extract.c

Source group: `group-008796-17ddd4c0dbd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/resolve/test-dns-packet-extract.c`

**Purpose**
- Exhaustive parser/validator test suite for `DnsPacket` extraction paths: header bits, query/reply validation, question parsing, RR decoding, EDNS(0)/OPT behavior, EDE/NSID option handling, compression rules, and many malformed-packet rejection cases.

**Important symbols/config**
- Bit macros for DNS header flags: `BIT_QR`, `BIT_AA`, `BIT_TC`, `BIT_RD`, `BIT_RA`, `BIT_AD`, `BIT_CD`.
- Core helpers:
- `check_answer_contains()` validates RR presence + section/cache flags.
- `check_cname_reply_compression()` reuses CNAME+A compression scenarios.
- `add_svcb_param()` constructs `DnsSvcParam` blobs for SVCB/HTTPS expected answers.
- Sectioned tests mirror parser API surface: `dns_packet_extract`, `dns_packet_validate_query`, `dns_packet_validate_reply`, `dns_packet_is_reply_for`, `dns_packet_ede_rcode`, `dns_packet_has_nsid_request`, formatting helpers.

**Dependencies**
- Internal resolver APIs: `dns-packet.h`, `dns-answer.h`, `dns-question.h`, `dns-rr.h`, `dns-type.h`.
- Test harness macros from `tests.h` (`ASSERT_OK`, `ASSERT_ERROR`, `ASSERT_TRUE`, etc.).

**Integration role**
- Acts as a protocol-conformance and robustness safety net for low-level DNS wire parsing in `systemd-resolved`.
- Encodes project policy choices (e.g., allowing some non-RFC-strict forms, rejecting others) as explicit behavior contracts.

**Risks**
- Very brittle to parser policy changes; small semantics changes can break many fixtures.
- Byte-level handcrafted packets are hard to maintain/review; offset mistakes are easy.
- Strong coverage of known cases, but still deterministic/unit-style (not a substitute for fuzz/property testing).

**Study notes**
- Read by section comments; each block maps directly to a parser feature/failure class.
- Pay attention to tests documenting intentional RFC deviations (SRV compression acceptance, SVCB alias param parsing).
- Error-code expectations (`EBADMSG` vs `EMSGSIZE`) are part of behavioral contract.

---

### `sources/base-system/systemd/src/resolve/test-dns-packet.c`

**Purpose**
- Validates `DnsResourceRecord` parsing/serialization round-trips from packet corpora and checks representation stability (string form + hash).
- Separately tests `dns_resource_record_get_cname_target()` semantics for CNAME vs DNAME.

**Important symbols/config**
- `HASH_KEY` and `hash()` use SipHash (`dns_resource_record_hash_func`) to verify stable hashing across round-trips.
- `verify_rr_copy()` checks deep-copy correctness and string equivalence.
- `test_packet_from_file(filename, canonical)`:
- Reads `.pkts` files.
- Parses RR from wire, serializes back (`canonical` true/false), reparses, then compares string + hash.
- `main()` discovers `test-resolve/*.pkts` with `safe_glob` unless filenames are passed explicitly.

**Dependencies**
- File/glob/log utilities: `fileio.h`, `glob-util.h`, `log.h`.
- RR/packet and hashing internals: `dns-packet.h`, `dns-rr.h`, `siphash24.h`, `unaligned.h`.

**Integration role**
- Corpus-driven regression guard for RR wire-format correctness and canonicalization behavior.
- Protects against copy/hash/string regressions that could affect caches/maps and debug output.

**Risks**
- Coverage depends on external `.pkts` corpus quality.
- Hash stability assertions can fail if hash input semantics evolve intentionally.
- Uses assert-heavy flow; failures are immediate and coarse-grained.

**Study notes**
- Start with `test_packet_from_file()` loop; it is the central invariant checker.
- CNAME/DNAME target logic tests clarify exact `-EUNATCH` vs success matching rules.

---

### `sources/base-system/systemd/src/resolve/test-dns-query.c`

**Purpose**
- Unit/smoke tests for `DnsQuery` lifecycle: construction, auxiliary query linking, CNAME/DNAME rewrite handling, string representation, and `dns_query_go()` behavior under controlled manager/scope setups.

**Important symbols/config**
- `checked_strdup()` hard-fails allocation in tests.
- `dns_query_new` tests enforce invariants:
- multi-key questions must share the same owner name,
- bypass packet mode constraints,
- query cap (`MAX_QUERIES` -> `EBUSY`).
- CNAME/DNAME processing:
- `dns_query_process_cname_one()` and `_many()` verify redirect counts, collected questions, and propagated trust/confidentiality/authoritative flags.
- `GoConfig` / `GoEnvironment` + `go_env_setup()` emulate manager/scope/server/search-domain topology for `dns_query_go()` smoke coverage.
- `intro()` disables resolver hooks via `SYSTEMD_RESOLVED_HOOK=0`.

**Dependencies**
- Resolver internals: `resolved-dns-query.h`, `resolved-dns-scope.h`, `resolved-dns-server.h`, `resolved-manager.h`, etc.
- Event loop: `sd-event.h`.

**Integration role**
- Bridges low-level packet/question objects with high-level resolver orchestration behavior.
- Verifies query state transitions and redirect handling that influence end-user resolution results.

**Risks**
- File/network side effects are acknowledged in comments; `dns_query_go()` is hard to fully isolate.
- `go_env_teardown()` calls `dns_server_unref(env->server)` twice (safe if nulling semantics hold, but noteworthy).
- Mostly state-based assertions; limited validation of asynchronous/network-path outcomes.

**Study notes**
- The large comment above `dns_query_go` explains real testability constraints; treat it as design context.
- Follow `exercise_dns_query_go()` to understand how bypass vs normal query paths differ.

---

### `sources/base-system/systemd/src/resolve/test-dns-question.c`

**Purpose**
- Unit tests for `DnsQuestion` API semantics: creation, insertion, matching, validation, equality, CNAME/DNAME redirection, dumping, first-name lookup, and merging.

**Important symbols/config**
- Core APIs under test:
- `dns_question_add`, `dns_question_new_address`, `dns_question_new_reverse`, `dns_question_new_service`
- `dns_question_matches_rr`, `dns_question_matches_cname_or_dname`
- `dns_question_is_valid_for_query`, `dns_question_is_equal`
- `dns_question_cname_redirect`, `dns_question_dump`, `dns_question_first_name`, `dns_question_merge`
- `HAVE_LIBIDN2` branches verify IDNA conversion behavior where enabled.

**Dependencies**
- Question/RR/type internals plus helpers: `dns-question.h`, `dns-rr.h`, `dns-type.h`, `in-addr-util.h`, `memstream-util.h`, `tests.h`.

**Integration role**
- Defines correctness of question normalization and comparison logic used upstream by query construction and CNAME handling.
- Ensures deterministic behavior for search/match and emitted debug text.

**Risks**
- Some tests assume ordering behavior (e.g., merge and dump output), which can be fragile if container semantics change.
- IDNA-path coverage is compile-option dependent.
- Focuses on API contracts, not stress/perf.

**Study notes**
- `dns_question_new_service` and `dns_question_cname_redirect` contain the densest policy logic.
- Equality tests clarify null/empty equivalence conventions used throughout resolver code.

