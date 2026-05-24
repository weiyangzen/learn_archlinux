# Research: sources/base-system/nftables/tests/monitor/testcases/set-concat-interval.t

Source group: `group-004190-a5ca2bbc5e0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/monitor/testcases/chain.t`
- **Purpose:** Validates monitor events for chain lifecycle in `inet` tables, including base chain attributes and deletion variants.
- **Important symbols/config:** `add/delete chain`; base-chain fields `type filter`, `hook input|ingress`, `priority filter=>0`, implicit `policy accept`; `devices` as scalar (`"lo"`) and array (`["eth1","lo"]`); JSON key `dev` shape changes with cardinality.
- **Dependencies:** Requires nft monitor test harness semantics (`I` input, `O` textual monitor output, `J` JSON monitor output), and existing table `inet t`.
- **Integration role:** Covers parser/serializer consistency between CLI normalization and JSON event payloads for chain ops, especially ingress device handling.
- **Risks:** Device list ordering/shape instability can cause flaky expectations; deleting with partial device selector (`eth1`) after multi-device add tests nuanced matching behavior.
- **Study notes:** Good reference for how monitor omits raw handles (`0` placeholder) and normalizes priority/policy even when not explicitly given in input.

### `sources/base-system/nftables/tests/monitor/testcases/flowtable-simple.t`
- **Purpose:** Tests flowtable add/delete monitor output, including single- and multi-device ingress bindings.
- **Important symbols/config:** `flowtable ip t ft { hook ingress priority 0; devices = {...}; }`; JSON `dev` as string vs array.
- **Dependencies:** Pre-creates `table ip t`; depends on flowtable support in nftables monitor JSON schema.
- **Integration role:** Verifies monitor event emission for flowtable object lifecycle and structured attributes (`hook`, `prio`, `dev`).
- **Risks:** Same scalar/array `dev` polymorphism risk as chain tests; deletion with constrained device selector may be backend-version-sensitive.
- **Study notes:** Minimal case isolates flowtable behavior from rule/set noise.

### `sources/base-system/nftables/tests/monitor/testcases/map-expr.t`
- **Purpose:** Validates map creation using `typeof` concat expressions and attached statements.
- **Important symbols/config:** `typeof meta day . meta hour : verdict`; `flags interval`; `counter;` statement becomes JSON `stmt: [{"counter": null}]`.
- **Dependencies:** Requires expression type-resolution support (`meta` keys and concat typing).
- **Integration role:** Exercises monitor JSON typing for expression-driven map definitions, not just plain `type X:Y`.
- **Risks:** Expression AST schema changes can break expected nested JSON (`type.typeof.concat`).
- **Study notes:** Useful template for complex map definitions with executable statements at map level.

### `sources/base-system/nftables/tests/monitor/testcases/object.t`
- **Purpose:** Covers monitor output for stateful/object entities: `counter`, `quota`, `limit`, `ct helper`, `ct timeout`.
- **Important symbols/config:** Byte conversion check (`25 mbytes` => `26214400`), limit defaults (`burst: 5`), CT object fields (`protocol`, `l3proto`, timeout `policy`).
- **Dependencies:** Requires table setup and kernel/userspace support for conntrack-related nft objects.
- **Integration role:** Broad schema regression guard for multiple object types and delete symmetry.
- **Risks:** Marked async behavior (`FIXME`) indicates potential nondeterminism between command and monitor output timing; CT features may be unavailable in reduced environments.
- **Study notes:** High-value file for validating unit conversions/default expansion and object-specific JSON field names (`"ct helper"`, `"ct timeout"`).

### `sources/base-system/nftables/tests/monitor/testcases/set-concat-interval.t`
- **Purpose:** Tests interval map with concatenated keys and embedded elements, confirming monitor emits split object+element events.
- **Important symbols/config:** `typeof udp length . @ih,32,32 : verdict`; `flags interval`; elements like `20-80 . 0x14 : accept`.
- **Dependencies:** Needs chain/table setup and support for raw payload selector syntax (`@ih,32,32`).
- **Integration role:** Ensures monitor decomposes single high-level map creation-with-elements into expected sequence (`add map`, then `add element`...).
- **Risks:** Element serialization for concat+range+verdict is structurally complex and prone to AST format drift.
- **Study notes:** Demonstrates that monitor output may intentionally differ from input granularity.

### `sources/base-system/nftables/tests/monitor/testcases/set-interval.t`
- **Purpose:** Regression coverage for interval sets in definitions and rule usage (named and anonymous), including prior crash scenario.
- **Important symbols/config:** `set` with `flags interval`; named reference `@s`; anonymous interval set `{20,30-40}`; concat range match (`ether saddr . ip saddr`).
- **Dependencies:** Requires table+chain plus parser support for interval, concat, anonymous set literals.
- **Integration role:** Connects set object monitoring with downstream rule-expression monitoring that consumes interval data.
- **Risks:** Comment notes historical crash on rule using interval set; high regression sensitivity around expression normalization.
- **Study notes:** Strong file for studying right-hand-side encoding in JSON (`"@s"` vs inline `"set": [...]`).

### `sources/base-system/nftables/tests/monitor/testcases/set-maps.t`
- **Purpose:** Verifies map element insertions for interval key ranges mapping to IPv4 addresses.
- **Important symbols/config:** Map type `inet_service: ipv4_addr`; interval key ranges `80-100`, `1024-65535`.
- **Dependencies:** Table and map creation; interval map support.
- **Integration role:** Confirms element event schema for key-value map entries (`elem.set` with `[key, value]` tuples).
- **Risks:** Large range boundaries may expose integer/ordering edge issues across implementations.
- **Study notes:** Compact example of monitor JSON tuple representation for map elements.

### `sources/base-system/nftables/tests/monitor/testcases/set-mixed.t`
- **Purpose:** Tests concurrent add/delete operations across interval and non-interval sets in same table.
- **Important symbols/config:** Two sets: `portrange` (interval) and `ports` (plain); batched `I` commands before single `O/J` block.
- **Dependencies:** Monitor harness must preserve command-event correspondence under quick successive operations.
- **Integration role:** Validates that mixed set types do not interfere with each other in event stream.
- **Risks:** Concurrency/ordering assumptions could be flaky under asynchronous monitor delivery.
- **Study notes:** Useful for understanding expected multi-event grouping semantics in one test stanza.

### `sources/base-system/nftables/tests/monitor/testcases/set-multiple.t`
- **Purpose:** Confirms concurrent element additions to two interval sets.
- **Important symbols/config:** `portrange` and `portrange2`; ranges `1024-65535` and `10-20`.
- **Dependencies:** Multiple set creation in same table; interval support.
- **Integration role:** Minimal multi-set isolation check for element routing (`name` field correctness).
- **Risks:** Mainly event ordering sensitivity when operations are adjacent.
- **Study notes:** Complements `set-mixed.t` by isolating interval-vs-interval behavior.

### `sources/base-system/nftables/tests/monitor/testcases/set-simple.t`
- **Purpose:** Extensive interval-set behavior test: adds, multi-element expansion, flush ordering, boundary handling, mixed add/delete.
- **Important symbols/config:** `flush set` emits reverse-order element deletes; lower boundary `0-10`; multi-input `{20-30,40-50}` splits into separate monitor events.
- **Dependencies:** Interval set semantics and stable monitor emission for add/delete/flush.
- **Integration role:** Core regression suite for interval element lifecycle and ordering guarantees.
- **Risks:** Reverse deletion order expectation may vary if implementation changes traversal strategy; batching mixed ops can expose race/order issues.
- **Study notes:** Best file to learn operational semantics of interval set mutation and monitor event decomposition.

### `sources/base-system/nftables/tests/monitor/testcases/simple.t`
- **Purpose:** Baseline monitor coverage for table/chain/rule operations plus insert/replace semantics and counter object add.
- **Important symbols/config:** Rule expressions (`accept`, TCP dport set match), `insert rule` with implicit counter init, `replace rule` represented as delete+add monitor events, comment propagation.
- **Dependencies:** Table/chain setup; rule handle mechanics in nft internals.
- **Integration role:** Smoke test for common CRUD paths and normalized monitor JSON for rule expressions.
- **Risks:** Handle numbers in textual `O` output (`handle 2`, `handle 5`) can be environment/order dependent; JSON intentionally abstracts with `handle: 0`.
- **Study notes:** Clarifies that replace is not a dedicated monitor primitive in expected stream (modeled as two events).

### `sources/base-system/nftables/tests/monitor/testcases/table.t`
- **Purpose:** Validates table add/delete monitor output, including table flags and comment fields.
- **Important symbols/config:** `flags dormant`; `comment "foo bar"`; delete symmetry.
- **Dependencies:** Basic table object support in nft monitor JSON.
- **Integration role:** Foundational coverage for top-level namespace object events.
- **Risks:** Text `O` output omits comment while JSON includes it, so parser differences between textual and JSON channels must be understood.
- **Study notes:** Good minimal reference for table-level metadata encoding (`flags` array, comment retention).

