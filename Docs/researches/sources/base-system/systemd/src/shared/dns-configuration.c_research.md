# Research: sources/base-system/systemd/src/shared/dns-configuration.c

Source group: `group-008811-94e3d31adf75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/shared/dns-answer.c`
- **Purpose:** Implements mutable/mergeable DNS answer sets (`DnsAnswer`) with deduplication, ordering, flag propagation, and helper queries.
- **Important symbols/config:** `DnsAnswerItem` keyed by `(ifindex, rr)` in an `OrderedSet`; `dns_answer_add_full()` TTL merge policy; section/cache/auth flags (`DnsAnswerFlags`); copy-on-write path via `dns_answer_reserve_or_clone()`.
- **Dependencies:** `dns-rr` (RR compare/hash/JSON/wire helpers), `dns-domain` (name checks), `ordered-set`, `siphash24`, `random-util`.
- **Integration role:** Central container used by packet parsing/building (`dns_packet_extract_answer()`, `dns_packet_append_answer()`), resolver cache logic, and DNSSEC/mDNS metadata handling.
- **Risks:** TTL merge behavior intentionally tolerates some RFC-2181 non-compliance unless `DNS_ANSWER_REFUSE_TTL_NO_MATCH`; ordering mutations (`order_by_scope`, `randomize`) can affect deterministic behavior in tests/debugging.
- **Study notes:** Track difference between `add_raw` (no merge logic) vs `add_full`; note empty answer is often represented as `NULL`.

### `sources/base-system/systemd/src/shared/dns-answer.h`
- **Purpose:** Public API and iteration macros for DNS answer containers.
- **Important symbols/config:** `DnsAnswerFlags`, `DnsAnswerItem` (`rr`, optional `rrsig`, `ifindex`, `until`), `DnsAnswer`; inline `dns_answer_add()`/`add_extend()` default `until=USEC_INFINITY`; iterator macros exposing RR, flags, ifindex, item.
- **Dependencies:** `ordered-set.h`, forward types (`DnsResourceRecord`, `DnsResourceKey`).
- **Integration role:** Contract used by DNS packet layer and resolver decision code for section attribution and cacheability metadata.
- **Risks:** API assumes callers respect mutability (`n_ref` checks in `.c`); misuse of iterator macros during removal requires care.
- **Study notes:** `DNS_ANSWER_REPLACE` and cleanup macros are heavily used for ownership-safe swaps.

### `sources/base-system/systemd/src/shared/dns-configuration.c`
- **Purpose:** Parses resolver configuration/state JSON into C structs (`DNSConfiguration`, `DNSServer`, `SearchDomain`, `DNSScope`) and exposes small query helpers.
- **Important symbols/config:** Dispatch tables for each JSON object/array; strict address-length vs family validation; `dns_configuration_from_json()` uses `SD_JSON_ALLOW_EXTENSIONS`; negative trust anchors sorted.
- **Dependencies:** `sd-json`, `json-util`, `ordered-set`, `set`, `in-addr-util`, `strv`.
- **Integration role:** Bridges `systemd-resolved` JSON/state surfaces to internal typed objects used by higher-level status/logic.
- **Risks:** Set/hash ops use `trivial_hash_func`/`trivial_compare_func`, so deduplication is pointer-identity-oriented, not semantic-field-based.
- **Study notes:** `dns_is_accessible()` checks current server first, then configured server list; `contains_search_domain()` is exact string match.

### `sources/base-system/systemd/src/shared/dns-configuration.h`
- **Purpose:** Declares DNS configuration data model and parser/query API.
- **Important symbols/config:** `DNSServer`, `SearchDomain`, `DNSScope`, `DNSConfiguration`; ownership/cleanup helpers; exported `dns_configuration_hash_ops`.
- **Dependencies:** `iovec`, `in_addr_union`, `OrderedSet`, `Set`.
- **Integration role:** Shared type boundary for components that consume parsed resolver configuration.
- **Risks:** String fields are raw heap pointers; consumers must follow ownership rules and free via provided destructors.
- **Study notes:** `DNSServer` stores both raw `iovec` address and normalized `in_addr_union` copy for convenience.

### `sources/base-system/systemd/src/shared/dns-domain.c`
- **Purpose:** Core DNS name/label utility layer: parsing, escaping, validation, comparison, suffix operations, reverse lookup names, service name composition/splitting, wire-format conversion, optional IDNA.
- **Important symbols/config:** `dns_label_unescape()/escape()`, `dns_name_*` family (equal/endswith/startswith/change_suffix/common_suffix), `dns_name_to_wire_format()/from_wire_format()`, `dns_service_join()/split()`, `dns_name_apply_idna()`, RFC-blocklist helper `dns_name_dont_resolve()`.
- **Dependencies:** hostname/UTF-8 helpers, hash/siphash, parse utils, in-addr helpers, optional `libidn2` runtime loading.
- **Integration role:** Foundational utility used by question, answer, RR, and packet serialization/parsing paths.
- **Risks:** Complex escape/suffix logic is error-prone; many functions return negative errno on malformed input, so callers must propagate carefully; IDNA can return “not implemented” (0) by design.
- **Study notes:** Name comparisons are label-wise case-insensitive; invalid DNS names fall back to raw string hashing/comparison in some paths.

### `sources/base-system/systemd/src/shared/dns-domain.h`
- **Purpose:** Public interface for DNS label/name manipulation and validation.
- **Important symbols/config:** `DNSLabelFlags`; inline validators `dns_name_is_valid()`/`dns_name_is_valid_ldh()` via normalization side effects; API surface for service naming and IDNA.
- **Dependencies:** forward declarations from shared DNS types.
- **Integration role:** Widely included utility header across resolver stack for canonical name operations.
- **Risks:** Mixed boolean/int return conventions (`>0 valid`, `0 false`, `<0 error`) require careful caller handling.
- **Study notes:** `dns_name_normalize()` is implemented as `dns_name_concat(s, NULL, ...)`, so normalization and validation are coupled.

### `sources/base-system/systemd/src/shared/dns-packet.c`
- **Purpose:** Full DNS packet builder/parser/validator for DNS, mDNS, and LLMNR, including EDNS(0), RR encoding/decoding, compression handling, and metadata extraction.
- **Important symbols/config:** `DnsPacket` lifecycle (`new`, `dup`, ref/unref), read/write primitives, compression map `names`, `dns_packet_append_rr()`/`read_rr()` large type switch, `dns_packet_extract()` (question+answer), EDNS OPT helpers (`append_opt`, `opt_is_good`, EDE/NSID parsing), TTL patching.
- **Dependencies:** `dns-answer`, `dns-question`, `dns-domain`, `dns-rr`, bitmap/set/hashmap/string-table/time helpers.
- **Integration role:** Serialization/deserialization backbone between network datagrams and structured resolver objects.
- **Risks:** Very large parser surface (many RR types, compression pointers, variable lengths) is security-sensitive; extensive defensive checks exist but complexity is high.
- **Study notes:** Distinct protocol-specific validation rules (DNS vs mDNS vs LLMNR) are enforced early; malformed/duplicated OPT handling intentionally downgrades EDNS support instead of always hard-failing.

### `sources/base-system/systemd/src/shared/dns-packet.h`
- **Purpose:** Declares packet structs, constants, enums, flags/macros, and packet API.
- **Important symbols/config:** `DnsProtocol`, `DnsPacketHeader`, packet size constants (`DNS_PACKET_SIZE_MAX`, EDNS-related defaults), header bit macros, RCODE/EDNS/EDE/SVCB key enums, multicast constants for mDNS/LLMNR.
- **Dependencies:** networking headers (`ip`, `ip6`, `udp`), resolved flag defs, shared DNS forward types.
- **Integration role:** Core interface contract for all packet encode/decode call sites.
- **Risks:** Macro-heavy API can hide endian/bitfield mistakes if misused; packet size limits must be respected by callers.
- **Study notes:** `dns_packet_size_max()` tolerates zero-initialized stack packets by defaulting to `DNS_PACKET_SIZE_MAX`.

### `sources/base-system/systemd/src/shared/dns-question.c`
- **Purpose:** Implements DNS question containers (`DnsQuestion`) and constructors/match/merge/redirect logic.
- **Important symbols/config:** `dns_question_add()` deduplicates by key+flags; `dns_question_is_valid_for_query()` enforces same-name invariant across all keys; constructors for address/reverse/service queries; `dns_question_cname_redirect()` rewrites names via CNAME/DNAME.
- **Dependencies:** `dns-domain`, `dns-rr`, `dns-type`, JSON helpers, socket IPv6 capability check.
- **Integration role:** Represents outgoing query keys and parsed incoming question sections; used by packet extraction and resolver flow control.
- **Risks:** Fixed-capacity allocation (`n_allocated`) means callers must size correctly; IDNA conversion path may return `-EALREADY` to signal “no useful conversion,” which callers must interpret correctly.
- **Study notes:** Merge path combines raw copy of first question and dedup-checked adds from second, preserving flags semantics.

### `sources/base-system/systemd/src/shared/dns-question.h`
- **Purpose:** Declares question data model, constructors, validators, merge helpers, JSON dispatch, and iteration macros.
- **Important symbols/config:** `DNS_QUESTION_ITEMS_MAX` (128 for JSON dispatch guard), `DnsQuestionFlags` (`WANTS_UNICAST_REPLY` for mDNS), flexible-array `DnsQuestion`.
- **Dependencies:** `sd-json`, shared DNS forward declarations.
- **Integration role:** Public API used by packet parser/builder and resolver query creation code.
- **Risks:** Iterator macros depend on caller discipline; question validity rules are not implicit in struct and require explicit checks.
- **Study notes:** `dns_question_first_key()`/`first_name()` are lightweight accessors often used in single-question fast paths.

