# Research: sources/base-system/nftables/doc/additional-commands.txt

Source group: `group-004162-7727299af931`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/nftables/doc/.gitignore`
- **Purpose:** Ignore generated manpage artifacts in `doc/` so source control tracks AsciiDoc sources, not build outputs.
- **Important symbols/config:** `libnftables.3`, `libnftables-json.5`, `nft.8`.
- **Dependencies:** Tied to manpage generation workflow from `.adoc`/`nft.txt`.
- **Integration role:** Keeps repository clean when docs are built locally or in packaging pipelines.
- **Risks/study notes:** If build targets change (new manpages), this list can go stale and generated files may get accidentally committed.

## `sources/base-system/nftables/doc/additional-commands.txt`
- **Purpose:** Documents non-core CLI commands, mainly `list hooks` and `monitor`.
- **Important symbols/config:**  
  - `list hooks [family]` and netdev form with `device`.  
  - Hook output format: `priority identifier [module_name]`.  
  - Kernel requirement: `CONFIG_NETFILTER_NETLINK_HOOK` / module `nfnetlink_hook`.  
  - `monitor [new|destroy] {tables|chains|sets|rules|elements|ruleset}` and `monitor trace`.
- **Dependencies:** Depends on kernel netfilter hook introspection and netlink event emission from `nf_tables`.
- **Integration role:** Included by `nft.txt` under “ADDITIONAL COMMANDS”; supplements operational introspection/troubleshooting.
- **Risks/study notes:** Behavior is kernel-feature dependent; monitor/trace output volume can be high; netdev hook listing is namespace and interface scoped.

## `sources/base-system/nftables/doc/build_pdfs.sh`
- **Purpose:** Convenience script to build PDF versions of manpages from AsciiDoc/man sources.
- **Important symbols/config:** `for i in *.adoc nft.txt; do a2x --doctype manpage --format pdf $i; done`.
- **Dependencies:** `a2x` toolchain and `dblatex` (explicitly noted in comments).
- **Integration role:** Packaging helper for distributors (example SlackBuild snippet included).
- **Risks/study notes:** Uses `*.adoc` glob + `nft.txt`; assumes execution from `doc/`; no error handling or quoting; build failures are not explained by script logic.

## `sources/base-system/nftables/doc/data-types.txt`
- **Purpose:** Canonical reference for nftables data types, symbolic constants, and parsing semantics.
- **Important symbols/config:**  
  - Core types: `integer`, `bitmask`, `string`, `boolean`, address types (`ipv4_addr`, `ipv6_addr`, `lladdr`), protocol types (`icmp_type`, `icmpv6_type`, etc.), conntrack types (`ct_state`, `ct_status`, `ct_event`, `ct_label`), `dccp_pkttype`.  
  - Critical semantic distinction: bitmask expression vs set lookup (`tcp flags syn,ack` vs `tcp flags { syn, ack }`).
- **Dependencies:** References runtime config `/etc/connlabel.conf`; maps interface type keywords to ARPHRD values.
- **Integration role:** Included into `nft.txt` “DATA TYPES”; foundational for expression/type checking and JSON schema alignment.
- **Risks/study notes:** Easy to misread bitmask/set semantics; host-name address resolution can introduce environment dependency; some wording has minor typos but intent is clear.

## `sources/base-system/nftables/doc/ispell_nft`
- **Purpose:** Project-specific dictionary for spell-checking nftables documentation.
- **Important symbols/config:** Large wordlist of protocol terms, keywords, names (`conntrack`, `nftrace`, `oifname`, etc.).
- **Dependencies:** Consumed by spell-check tooling (e.g., `ispell`/doc lint flow).
- **Integration role:** Reduces false positives during doc QA.
- **Risks/study notes:** Contains potentially outdated/misspelled entries too; maintainers should review additions to avoid normalizing accidental typos.

## `sources/base-system/nftables/doc/libnftables-json.adoc`
- **Purpose:** Formal user-facing schema and semantics for libnftables JSON input/output (`libnftables-json(5)`).
- **Important symbols/config:**  
  - Top-level envelope: `{ "nftables": [ ... ] }`.  
  - Command wrappers: `add|replace|create|insert|delete|list|reset|flush|rename`.  
  - `metainfo` object with `json_schema_version`.  
  - Object models for tables/chains/rules/sets/maps/elements/flowtables/stateful objects/CT objects.  
  - Statement and expression grammars (`match`, `nat`, `log`, `payload`, `meta`, `fib`, `ct`, etc.).
- **Dependencies:** Coupled to libnftables parser/executor behavior and kernel nf_tables capabilities; references `nft -j` semantics.
- **Integration role:** Machine-interface contract for applications embedding nftables via JSON.
- **Risks/study notes:**  
  - Explicit vs implicit rule-object semantics differ (`handle` positioning ignored in implicit import/export objects).  
  - Some grammar snippets show minor textual inconsistencies/typos; treat parser behavior as authoritative when in doubt.  
  - Forward/backward schema compatibility hinges on `json_schema_version`.

## `sources/base-system/nftables/doc/libnftables.adoc`
- **Purpose:** C API manual for embedding nftables frontend library (`libnftables(3)`).
- **Important symbols/config:**  
  - Context lifecycle: `nft_ctx_new/free`.  
  - Execution: `nft_run_cmd_from_buffer/filename`.  
  - Input flags (`NFT_CTX_INPUT_NO_DNS`, `NFT_CTX_INPUT_JSON`).  
  - Output flags (`JSON`, `HANDLE`, `STATELESS`, numeric modes, `TERSE`, `ECHO`, etc.).  
  - Debug masks (`NFT_DEBUG_*`).  
  - Buffered output/error APIs and include-path/variable management.
- **Dependencies:** Links with `-lnftables`; optional JSON handling references `libnftables-json(5)`; interacts with stdio and netlink.
- **Integration role:** Primary embedding interface for third-party apps needing nft command execution without shelling out.
- **Risks/study notes:**  
  - Output buffers are internal/static and can be overwritten by later operations.  
  - DNS/service/reverse lookup flags can impact latency and determinism.  
  - Dry-run validates without commit but does not model every runtime side effect.

## `sources/base-system/nftables/doc/nft.txt`
- **Purpose:** Main `nft(8)` CLI manual: syntax, object model, evaluation semantics, and operational guidance.
- **Important symbols/config:**  
  - CLI flags for input (`-f`, `-D`, `-I`, `-c`, `-o`), output formatting (`-a`, `-s`, `-t`, `-n`, `-j`, etc.), debugging (`-d`).  
  - Core object commands: ruleset/table/chain/rule/set/map/element/flowtable/stateful objects.  
  - Address-family and hook matrix, chain type/hook constraints, priority names (`raw`, `mangle`, `dstnat`, `filter`, `srcnat`).  
  - Inclusion of subdocs: `data-types`, `primary-expression`, `payload-expression`, `statements`, `stateful-objects`, `additional-commands`.
- **Dependencies:** Strongly coupled to kernel netfilter/nftables feature set and version-specific behavior.
- **Integration role:** Central documentation hub tying all subordinate doc files into one manpage.
- **Risks/study notes:**  
  - Evaluation semantics are subtle: `accept` is not globally final across later base chains; `drop` is globally terminal.  
  - Several features are kernel-version gated (e.g., inet ingress, NAT behavior nuances).  
  - Includes operational caveats (e.g., include-path rules, wildcard behavior, set flags compatibility).

## `sources/base-system/nftables/doc/payload-expression.txt`
- **Purpose:** Reference for payload/header matching expressions across L2/L3/L4, tunneling, extension headers, and raw payload access.
- **Important symbols/config:**  
  - Header families: `ether`, `vlan`, `arp`, `ip`, `ip6`, `tcp`, `udp`, `sctp`, `dccp`, `ah`, `esp`, `gre`, `geneve`, `gretap`, `vxlan`.  
  - Raw form: `@base,offset,length` with bases `ll|nh|th|ih`.  
  - Extension/header-existence checks (`exthdr`, `tcp option`, `ip option`, `dccp option`).  
  - Conntrack expression syntax and type table.
- **Dependencies:** Kernel protocol parsing, interface config (e.g., VLAN `reorder_hdr`), GRO/GSO behavior, conntrack.
- **Integration role:** Included in `nft.txt` payload-expression chapter; practical packet field matching cookbook.
- **Risks/study notes:**  
  - Raw expressions do not auto-create protocol dependencies; users must guard with explicit protocol matches.  
  - `ip6 nexthdr` only inspects immediate next header; `meta l4proto` is safer for transport-level intent.  
  - Length fields can be misleading on large/GSO packets; `meta length` is often preferable.

## `sources/base-system/nftables/doc/primary-expression.txt`
- **Purpose:** Defines primary non-payload expressions: `meta`, `socket`, `osf`, `fib`, `rt`, `ipsec`, `numgen`, hash.
- **Important symbols/config:**  
  - `meta` keys include interfaces, marks, UID/GID, `nftrace`, time/day/hour, cgroup, ipsec flags.  
  - `socket` supports `transparent`, `mark`, `wildcard`, and `cgroupv2 level`.  
  - `fib` tuple/result grammar and hook limitations.  
  - `numgen`, `jhash`, `symhash` for deterministic/probabilistic steering.
- **Dependencies:** `/etc/iproute2/*` symbol maps, cgroup setup, socket state lookup, routing tables/rules.
- **Integration role:** Included by `nft.txt` as foundational expression grammar for many statements/maps/vmaps.
- **Risks/study notes:**  
  - `iif`/`oif` (index-based) vs `iifname`/`oifname` (name-based) semantics differ significantly for renamed/dynamic interfaces.  
  - Some expressions are hook-scoped (not universally valid).  
  - Time/day/hour matching uses local interpretation and mixed numeric/string formats; consistency matters.

## `sources/base-system/nftables/doc/stateful-objects.txt`
- **Purpose:** Documents named stateful object definitions and usage: CT helper/timeout/expectation, counters, quotas.
- **Important symbols/config:**  
  - Object CRUD/list commands and per-object spec fields (`protocol`, `l3proto`, `policy`, `size`, `timeout`, `comment`).  
  - CT helper assignment timing constraint (after conntrack lookup).  
  - CT timeout state names and example of flow-specific timeout tuning.
- **Dependencies:** Conntrack subsystem, helper backends/modules, optional `conntrack` userspace for observation.
- **Integration role:** Included by `nft.txt` under “STATEFUL OBJECTS”; complements statement-level references like `ct helper set`.
- **Risks/study notes:**  
  - Hook/priority ordering is critical for CT-related behavior correctness.  
  - Misconfigured timeout/expectation policies can break protocol behavior.  
  - Quota/counter initialization and reset semantics matter for replication/state restore workflows.

## `sources/base-system/nftables/doc/statements.txt`
- **Purpose:** Comprehensive statement semantics for rule actions and control flow.
- **Important symbols/config:**  
  - Verdicts: `accept`, `drop`, `jump`, `goto`, `return`, `continue`, including anonymous chains.  
  - Stateful/action statements: `log`, `reject`, `ct`, `meta`, `limit`, `nat`, `tproxy`, `synproxy`, `queue`, `dup`, `fwd`, dynamic `set`, `map`, `vmap`, `flow`, `xt`.
  - Explicit terminal vs non-terminal behavior and verdict-implying statements.
- **Dependencies:** Netfilter hooks/chain types, conntrack, NFLOG/NFQUEUE userspace, routing policy, kernel NAT/synproxy support.
- **Integration role:** Included by `nft.txt` under “STATEMENTS”; operational core of rule behavior.
- **Risks/study notes:**  
  - Statement validity depends on chain type/hook (especially NAT, reject, notrack, ct zone/helper).  
  - `tproxy` is non-terminal in nftables (unlike legacy expectations), so explicit verdicting is often required.  
  - Dynamic set updates require careful flags (`dynamic`, `timeout`) and bounded size to avoid memory pressure.

