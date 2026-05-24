# Research: sources/base-system/nftables/tests/py/any/rawpayload.t.json.output

Source group: `group-004192-cc17eda96374`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/nftables/tests/py/any/counter.t`
- Purpose: parser/semantic test for `counter` expression across `ip/ip6/inet/arp/bridge/netdev` families and hooks.
- Important symbols/config: chain declarations (`input`, `ingress`), accepted forms (`counter`, explicit `packets`/`bytes`, reordered fields), one fail-less matrix.
- Dependencies/integration: validates front-end normalization before JSON/payload generation in related `counter.t.*` files.
- Risks/study notes: cross-family coverage is broad but only static rule encoding is tested (no runtime counter increments).

### FILE: `sources/base-system/nftables/tests/py/any/counter.t.json`
- Purpose: expected JSON AST for `counter` statements with/without explicit initial values.
- Important symbols/config: `{"counter":{"bytes":...,"packets":...}}` payload; confirms field order in input does not matter.
- Dependencies/integration: pairs with `.t` input and compared against parser export.
- Risks/study notes: represents author-intent AST, not canonical re-export behavior.

### FILE: `sources/base-system/nftables/tests/py/any/counter.t.json.output`
- Purpose: canonicalized output expectation after rule round-trip/export.
- Important symbols/config: every case normalizes to `{"counter": null}`.
- Dependencies/integration: captures that runtime counter state is not serialized as static rule configuration.
- Risks/study notes: easy source of false assumptions if tooling expects initial packet/byte values to survive export.

### FILE: `sources/base-system/nftables/tests/py/any/counter.t.payload`
- Purpose: expected low-level netlink-like payload form.
- Important symbols/config: emits `[ counter pkts X bytes Y ]` in kernel-facing order.
- Dependencies/integration: grounds JSON/parser expectations in backend expression encoding.
- Risks/study notes: only `ip` payload shown; family-specific backend differences are not exercised here.

### FILE: `sources/base-system/nftables/tests/py/any/ct.t`
- Purpose: large conformance suite for conntrack (`ct`) match/set syntax and validation.
- Important symbols/config: covers `state`, `direction`, `status`, `mark`, `expiration`, `helper`, concatenations/vmaps, `event`, `label`, `zone`, `id`, `count`, `notrack`, plus many explicit `fail` cases.
- Dependencies/integration: relies on conntrack-enabled expressions and interacts with `meta` values (`mark`) and map/set syntax.
- Risks/study notes: historical bug comments (assertion in set inequality path) indicate regression-sensitive evaluator code; mixed numeric/symbolic forms demand careful canonicalization tests.

### FILE: `sources/base-system/nftables/tests/py/any/ct.t.json`
- Purpose: expected AST mapping of `ct.t` accepted rules.
- Important symbols/config: `match`, `mangle`, `vmap`, concat, range/set constructs, directional keys (`dir`), bitwise ops, event masks.
- Dependencies/integration: bridges high-level syntax to structured rule representation used by round-trip tests.
- Risks/study notes: includes both symbolic and numeric literals (e.g., hex strings vs ints), so type normalization is a key correctness axis.

### FILE: `sources/base-system/nftables/tests/py/any/ct.t.json.output`
- Purpose: normalized output after parser/export canonicalization.
- Important symbols/config: reorders sets, resolves names to numbers (and vice versa in some fields), folds xor/or expressions to constants in output.
- Dependencies/integration: documents canonical export behavior expected from nft output layer.
- Risks/study notes: semantic-preserving rewrites are substantial; tooling comparing raw ASTs must tolerate normalization.

### FILE: `sources/base-system/nftables/tests/py/any/ct.t.payload`
- Purpose: backend instruction expectations for conntrack rules.
- Important symbols/config: `ct load/set`, `lookup`, `byteorder`, range/bitwise compares, `connlimit` for `ct count`, map/vmap/set materialization.
- Dependencies/integration: validates translation to netlink VM-style ops and conntrack runtime keys.
- Risks/study notes: payload reveals endian conversions and bitmask expansions that are easy to break when modifying evaluator/back-end emitters.

### FILE: `sources/base-system/nftables/tests/py/any/icmpX.t.netdev`
- Purpose: netdev-hook tests for ICMP/ICMPv6 type matching.
- Important symbols/config: ingress/egress chains on `lo`; validates explicit protocol guard plus shorthand `icmp type`/`icmpv6 type`.
- Dependencies/integration: depends on netdev family parsing and protocol aliasing.
- Risks/study notes: limited to `echo-request`; broader ICMP type/code matrix not covered.

### FILE: `sources/base-system/nftables/tests/py/any/icmpX.t.netdev.payload`
- Purpose: low-level packet field extraction expectations for ICMP rules.
- Important symbols/config: ethernet protocol checks, IPv4 protocol / IPv6 nexthdr checks, transport byte compare for type.
- Dependencies/integration: verifies shorthand and explicit forms compile identically.
- Risks/study notes: offsets are protocol-specific; any header-offset regression would surface here.

### FILE: `sources/base-system/nftables/tests/py/any/last.t`
- Purpose: syntax validation for `last` expression.
- Important symbols/config: accepts bare `last` and `last used 300s`; rejects invalid unit token.
- Dependencies/integration: spans multiple families/hooks similar to counter test.
- Risks/study notes: semantic/runtime “last used” behavior is not tested, only parse/emit.

### FILE: `sources/base-system/nftables/tests/py/any/last.t.json`
- Purpose: expected AST for `last` constructs.
- Important symbols/config: bare `{"last":null}` and parameterized `{"last":{"used":300000}}` (ms).
- Dependencies/integration: confirms duration normalization in JSON input expectation.
- Risks/study notes: differs from output normalization behavior below.

### FILE: `sources/base-system/nftables/tests/py/any/last.t.json.output`
- Purpose: canonical output expectation for `last used`.
- Important symbols/config: normalized to `{"last":null}`.
- Dependencies/integration: mirrors behavior where runtime “used” state is not preserved in exported rule config.
- Risks/study notes: potential confusion for users expecting persisted time constraints.

### FILE: `sources/base-system/nftables/tests/py/any/last.t.payload`
- Purpose: backend payload for last-expression rules.
- Important symbols/config: `[ last never ]` vs `[ last 300000 ]`.
- Dependencies/integration: ties textual syntax to kernel expression encoding.
- Risks/study notes: only two examples; corner-case durations not covered here.

### FILE: `sources/base-system/nftables/tests/py/any/limit.t`
- Purpose: rate-limiter syntax/validation matrix for packet and byte modes.
- Important symbols/config: periods (`second/minute/hour/day/week`), `over` inversion, burst handling, unit parsing (`bytes/kbytes/mbytes`), whitespace robustness cases.
- Dependencies/integration: spans standard families plus netdev hooks.
- Risks/study notes: default burst behavior and packet-vs-byte burst constraints are subtle and regression-prone.

### FILE: `sources/base-system/nftables/tests/py/any/limit.t.json`
- Purpose: expected AST for limit expressions.
- Important symbols/config: `rate`, `per`, optional `burst`/`burst_unit`, optional `inv` for `over`, plus unitized rates.
- Dependencies/integration: connects parser tokenization (including loose spacing) to normalized structure.
- Risks/study notes: some defaults (e.g., implicit burst) are absent here and appear only in `.json.output`.

### FILE: `sources/base-system/nftables/tests/py/any/limit.t.json.output`
- Purpose: canonical output with defaults applied.
- Important symbols/config: packet rates gain default `burst: 5`; byte rates carry `burst: 0` and `burst_unit: "bytes"`.
- Dependencies/integration: defines round-trip output invariants for tooling.
- Risks/study notes: default injection can create noisy diffs if input didn’t specify burst fields.

### FILE: `sources/base-system/nftables/tests/py/any/limit.t.payload`
- Purpose: backend representation of limiter rules.
- Important symbols/config: compiled numeric rates (bytes converted), type flags (`packets`/`bytes`), inversion flag bit (`0x1` for `over`).
- Dependencies/integration: validates parser->backend conversion for units and bursts.
- Risks/study notes: large numeric conversions (mbytes) can expose overflow/width issues in downstream consumers.

### FILE: `sources/base-system/nftables/tests/py/any/log.t`
- Purpose: logging action syntax and constraint checks.
- Important symbols/config: levels (`emerg`..`audit`), `group`, `prefix`, `snaplen`, `queue-threshold`, `flags`, and failure rules for invalid combinations.
- Dependencies/integration: tests log action policy constraints, especially special `audit` restrictions.
- Risks/study notes: contains TODO comment acknowledging known parser-policy mismatch for `queue-threshold` requirement.

### FILE: `sources/base-system/nftables/tests/py/any/log.t.json`
- Purpose: expected AST for valid log expressions.
- Important symbols/config: `{"log":{...}}` with level/group/prefix/snaplen/flags; flags represented as list or `"all"`.
- Dependencies/integration: canonical parser target for log options aggregation.
- Risks/study notes: mixed scalar/list representation for flags can complicate strict schema consumers.

### FILE: `sources/base-system/nftables/tests/py/any/log.t.json.output`
- Purpose: output normalization expectations.
- Important symbols/config: `log level warn` collapses to `log:null`; full flag set compacts to `["all"]`.
- Dependencies/integration: documents exporter simplifications.
- Risks/study notes: loss of explicit-but-default level and expanded flags can surprise diff-based audits.

### FILE: `sources/base-system/nftables/tests/py/any/log.t.payload`
- Purpose: backend log opcode encoding.
- Important symbols/config: numeric level mapping, group/snaplen/qthreshold fields, expanded flag bits (`tcpseq`, `tcpopt`, `ipopt`, `uid`, `macdecode`).
- Dependencies/integration: validates textual flags map to kernel-level log flags.
- Risks/study notes: one-to-many and many-to-one flag mappings need careful maintenance.

### FILE: `sources/base-system/nftables/tests/py/any/meta.t`
- Purpose: comprehensive suite for `meta` key match/set operations and aliases.
- Important symbols/config: keys include `length/protocol/l4proto/priority/mark/iif/oif/*name/*type/skuid/skgid/pkttype/cpu/*group/cgroup/random/time/day/hour`, concatenations, maps, and expression writes.
- Dependencies/integration: touches many subsystems (interface metadata, users/groups, VLAN payload fields, temporal keys, routing classid aliasing).
- Risks/study notes: includes documented known bugs (`nftrace`) and complex time/hour semantics; very high regression surface.

### FILE: `sources/base-system/nftables/tests/py/any/meta.t.json`
- Purpose: expected AST for accepted `meta` expressions.
- Important symbols/config: rich use of `match`, `mangle`, sets/ranges, concat/vmap, temporal string forms, map with payload key (`vlan id`).
- Dependencies/integration: central reference for parser behavior across heterogeneous meta key types.
- Risks/study notes: key typing is heterogeneous (strings, numbers, named enums), so serializer consistency is critical.

### FILE: `sources/base-system/nftables/tests/py/any/meta.t.json.output`
- Purpose: canonical output normalization for meta rules.
- Important symbols/config: resolves aliases (`vlan`->`8021q`, ids->names and vice versa), numeric conversions for hex/user names, canonical time/day/hour formatting, set reordering.
- Dependencies/integration: captures exporter’s semantic normalization rules.
- Risks/study notes: normalization can be non-intuitive (e.g., `23:59:60` -> `00:00`), requiring careful interpretation in audits.

### FILE: `sources/base-system/nftables/tests/py/any/meta.t.payload`
- Purpose: backend VM instruction expectations for meta expressions in non-bridge paths.
- Important symbols/config: `meta load/set`, endian/range handling, string comparisons as fixed words, concatenated lookups, VLAN-id extraction sequence with interface/type guards.
- Dependencies/integration: validates low-level implementation for broad meta feature set.
- Risks/study notes: payload shows nuanced operator lowering (`range neq` for wrap-around hour ranges), easy to regress if optimizer rewrites logic.

### FILE: `sources/base-system/nftables/tests/py/any/meta.t.payload.bridge`
- Purpose: bridge-family-specific payload for VLAN-id-to-mark mapping rules.
- Important symbols/config: omits non-bridge guard checks and directly inspects link headers.
- Dependencies/integration: complements generic payload to ensure family-specific backend emission.
- Risks/study notes: bridge path divergence means fixes must be verified in both payload variants.

### FILE: `sources/base-system/nftables/tests/py/any/objects.t`
- Purpose: tests declaration of named stateful objects.
- Important symbols/config: object defs `%cnt1` counter, `%qt*` quota, `%lim*` limit with regular and `over` modes.
- Dependencies/integration: validates object parser for reusable stateful primitives.
- Risks/study notes: only declaration syntax is exercised; rule attachment/use behavior is outside this file.

### FILE: `sources/base-system/nftables/tests/py/any/queue.t`
- Purpose: NFQUEUE action syntax/validation tests.
- Important symbols/config: fixed numbers/ranges, flags (`bypass`, `fanout`), hashed queue selection (`symhash`, `jhash`), numgen/map-derived queue numbers, fail cases for invalid combos.
- Dependencies/integration: integrates with `meta` expressions for dynamic queue assignment.
- Risks/study notes: constraint logic is strict and mode-specific; invalid flag/hash combinations are explicitly guarded.

### FILE: `sources/base-system/nftables/tests/py/any/queue.t.json`
- Purpose: expected AST for valid queue actions.
- Important symbols/config: `queue.num` accepts scalar/range/hash/numgen/map; `flags` may be scalar or list.
- Dependencies/integration: maps high-level queue grammar into structured representation.
- Risks/study notes: mixed scalar/list `flags` mirrors same schema tension seen in log tests.

### FILE: `sources/base-system/nftables/tests/py/any/queue.t.json.output`
- Purpose: canonical output normalization for queue actions.
- Important symbols/config: default bare `queue` becomes `num:0`; single flags normalized to one-element arrays; map entry order canonicalized.
- Dependencies/integration: defines stable exporter output shape.
- Risks/study notes: deterministic ordering matters for reproducible config diffs.

### FILE: `sources/base-system/nftables/tests/py/any/queue.t.payload`
- Purpose: backend encoding for queue actions.
- Important symbols/config: direct queue opcodes, hash/numgen precompute into register then `queue sreg_qnum`, flag emission.
- Dependencies/integration: verifies dynamic queue-number expressions compile to register-based queue op.
- Risks/study notes: register allocation and concat width assumptions are potential backend fragility points.

### FILE: `sources/base-system/nftables/tests/py/any/quota.t`
- Purpose: syntax/acceptance tests for quota match with units and inversion.
- Important symbols/config: values in bytes/kbytes/mbytes, very large totals, `over` variant.
- Dependencies/integration: stateful quota primitive across multiple families/hooks.
- Risks/study notes: only parse/emit; runtime consumption behavior not validated here.

### FILE: `sources/base-system/nftables/tests/py/any/quota.t.json`
- Purpose: expected AST for quota rules.
- Important symbols/config: `quota.val`, `val_unit`, optional `inv`.
- Dependencies/integration: companion representation for rule serializer tests.
- Risks/study notes: unit conversion is deferred to payload layer, so AST consumers must not assume byte-normalized values.

### FILE: `sources/base-system/nftables/tests/py/any/quota.t.payload`
- Purpose: backend quota encoding with byte-normalized constants.
- Important symbols/config: `quota bytes <value> consumed 0 flags <0|1>`; `flags 1` corresponds to `over`.
- Dependencies/integration: confirms unit scaling and inversion flag mapping.
- Risks/study notes: large mbyte values test high-range integer handling.

### FILE: `sources/base-system/nftables/tests/py/any/rawpayload.t`
- Purpose: tests raw payload addressing/masking for link/network/transport/inner headers and bitfield writes.
- Important symbols/config: forms like `@th,off,len`, `@nh`, `@ll`, `@ih`; includes match, set, and validation failures for bad bit lengths/ranges.
- Dependencies/integration: intersects with protocol guards (`meta l4proto`) and standard payload abstraction (`tcp dport` equivalence).
- Risks/study notes: bit-granular operations are error-prone; out-of-range and non-byte-aligned handling is a core risk area.

### FILE: `sources/base-system/nftables/tests/py/any/rawpayload.t.json`
- Purpose: expected AST for raw payload expressions.
- Important symbols/config: `payload` nodes with `base/offset/len`, bitwise-masked comparisons, `mangle` payload writes for inner-header bitfields.
- Dependencies/integration: reference shape for parser output before canonical rewrite.
- Risks/study notes: expresses both protocol-specific symbolic and raw coordinate forms, which are later normalized differently.

### FILE: `sources/base-system/nftables/tests/py/any/rawpayload.t.json.output`
- Purpose: canonical output for selected rawpayload rules.
- Important symbols/config: rewrites `@th,16,16` to semantic `dport`; converts protocol names to numbers; normalizes bit-test form for `@ll,0,1`.
- Dependencies/integration: documents optimizer/canonicalizer equivalence transformations.
- Risks/study notes: aggressive rewriting means source intent may be less obvious post-export.

### FILE: `sources/base-system/nftables/tests/py/any/rawpayload.t.payload`
- Purpose: backend instruction expectations for raw payload reads/writes.
- Important symbols/config: `payload load/write`, bitwise masks/shifts for non-byte fields, header-base addressing conversion (`offset` bits -> byte/bit ops).
- Dependencies/integration: verifies low-level correctness for both match and in-place packet modification paths.
- Risks/study notes: checksum flags on writes and bit packing logic are high-impact correctness points.

### FILE: `sources/base-system/nftables/tests/py/any/rt.t`
- Purpose: route metadata (`rt`) expression tests.
- Important symbols/config: `rt classid`, `rt ipsec exists/missing`.
- Dependencies/integration: depends on route metadata keys exposed to nft expressions.
- Risks/study notes: minimal scope; only a few keys covered.

### FILE: `sources/base-system/nftables/tests/py/any/rt.t.json`
- Purpose: expected AST for `rt` tests.
- Important symbols/config: `{"rt":{"key":"classid|ipsec"}}` with boolean right-hand side for existence checks.
- Dependencies/integration: parser reference for route-key expressions.
- Risks/study notes: `classid "cosmos"` symbolic mapping relies on runtime/classifier tables not visible here.

### FILE: `sources/base-system/nftables/tests/py/any/rt.t.payload`
- Purpose: backend encoding for route metadata matches.
- Important symbols/config: `rt load classid/ipsec` then `cmp eq` against encoded values.
- Dependencies/integration: validates route-key to register-load lowering.
- Risks/study notes: classid sample compiles to zero in payload, reinforcing that symbolic names may resolve externally.

### FILE: `sources/base-system/nftables/tests/py/any/tcpopt.t`
- Purpose: extensive TCP option parser/semantic suite, including presence/value checks, mutation, subtype enums, and reset.
- Important symbols/config: named options (`maxseg`, `sack*`, `timestamp`, `mptcp`, etc.), raw numeric option access, field selectors (`length/size/left/right/tsval/...`), fail cases, subtype concat with `tcp dport`.
- Dependencies/integration: integrates TCP option extension-header parser with payload and set/map facilities.
- Risks/study notes: rich option-field matrix and aliases (`sack0` vs `sack`) create high aliasing/offset regression risk.

### FILE: `sources/base-system/nftables/tests/py/any/tcpopt.t.json`
- Purpose: expected AST for valid TCP option rules.
- Important symbols/config: `tcp option` nodes with `name/field/base/offset/len`, match/mangle/reset actions, MPTCP subtype symbolic values and concat sets.
- Dependencies/integration: formal model of TCP option grammar for JSON round-trip tests.
- Risks/study notes: supports both symbolic and numeric option identifiers; canonicalization behavior must keep equivalence.

### FILE: `sources/base-system/nftables/tests/py/any/tcpopt.t.json.output`
- Purpose: output normalization checks for alias handling.
- Important symbols/config: `sack0 left/right` normalize to `sack left/right`.
- Dependencies/integration: exporter alias canonicalization test.
- Risks/study notes: small file but critical for avoiding duplicate semantic forms in rendered rules.

### FILE: `sources/base-system/nftables/tests/py/any/tcpopt.t.payload`
- Purpose: backend instruction expectations for TCP option operations.
- Important symbols/config: `exthdr load/write/reset tcpopt`, `present` checks, bitwise nibble extraction for MPTCP subtype, set lookups for subtype sets/concat pairs.
- Dependencies/integration: validates lowering of high-level tcpopt expressions to extension-header VM ops.
- Risks/study notes: option offsets/lengths and subtype bit handling are delicate; wrong masks or offsets silently misclassify traffic.

