# Research: sources/base-system/nftables/src/netlink_linearize.c

Source group: `group-004182-4748cccdc4ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/nftables/src/netlink_linearize.c`
- **Purpose**: Core AST-to-netlink serializer for rules. It converts parsed `expr`/`stmt` trees into ordered `nftnl_expr` objects attached to one `nftnl_rule`.
- **Important symbols/config**:
  - Register management: `get_register()`, `release_register()`, `ctx->reg_low`, `NFT_REG_*`.
  - Dispatchers: `netlink_gen_expr()` (by `expr->etype`), `netlink_gen_stmt()` (by `stmt->type`).
  - Expr location tracking: `nft_expr_loc_add/find` hash table (`NFT_EXPR_LOC_HSIZE`) for mapping generated netlink exprs back to source locations.
  - Specialized generators for payload/meta/exthdr/ct/nat/tproxy/dynset/map/queue/etc.
  - Debug path in `netlink_linearize_rule()` emits netlink-formatted rule when `NFT_DEBUG_NETLINK` is set.
- **Dependencies**: internal parser IR types (`rule.h`, `statement.h`, `expression.h`), register sizing helpers, GMP-backed data linearization helpers, libnftnl expression/rule APIs, nf_tables uapi constants.
- **Integration role**: This is the final lowering stage before sending rules to kernel netfilter via netlink; nearly every feature expression/statement eventually flows through this file.
- **Risks / edge cases**:
  - Heavy manual register accounting; mistakes trigger `BUG()`/asserts (hard failure).
  - `netlink_gen_inner_expr()` casts away `const` and mutates payload base in-place.
  - Prefix handling temporarily rewrites `expr->left->len` for byte-aligned prefixes.
  - Some paths use `nftnl_rule_add_expr()` directly instead of `nft_rule_add_expr()` (can skip expr-location mapping).
  - Many unsupported/invalid combinations terminate via `BUG()` rather than recoverable errors.
- **Study notes**:
  - Trace flow in order: `netlink_linearize_rule` -> `netlink_gen_stmt` -> `netlink_gen_expr`.
  - Focus on NAT/dynset/map/concat paths; they are register- and feature-dense.
  - When debugging serialization mismatches, inspect `NFT_DEBUG_NETLINK` output and expr-location table usage.

### FILE: `sources/base-system/nftables/src/nfnl_osf.c`
- **Purpose**: Loads/removes passive OS fingerprint entries (`pf.os`) into kernel OSF database through nfnetlink.
- **Important symbols/config**:
  - Signature file path: `OS_SIGNATURES` (`DEFAULT_INCLUDE_PATH "/nftables/osf/pf.os"`).
  - Delimiters and parser limits: `OSFPDEL`, `OPTDEL`, `MAXOPTSTRLEN`.
  - Option-kind table: `IANA_opts[]` maps symbolic option tokens to TCP option kind/length.
  - Entry point: `nfnl_osf_load_fingerprints(ctx, del)`.
- **Dependencies**: `libmnl` message builders, nfnetlink/nfnetlink_osf UAPI, OSF structs (`nf_osf_user_finger`), filesystem I/O.
- **Integration role**: Operational tooling path for OS fingerprint database management; complements `osf` match expression support.
- **Risks / edge cases**:
  - Parser mutates line buffer in place; format strictness is hardcoded (`cnt == 8` colons).
  - `strtoul` conversions are minimally validated (limited range/error checking).
  - Fixed buffer truncation risk in option/genre/version/subtype fields.
  - Behavior differences between add/remove are kernel-protocol sensitive; remove path sends message without `OSF_ATTR_FINGER`.
- **Study notes**:
  - Read expected `pf.os` format before changing parser logic.
  - Verify with kernel OSF support and `NFT_DEBUG_MNL` logs to inspect netlink transactions.

### FILE: `sources/base-system/nftables/src/nftutils.c`
- **Purpose**: Thread-aware wrappers for protocol/service name lookup (`proto number <-> name`, `port -> service name`).
- **Important symbols/config**:
  - `NETDB_BUFSIZE` (2048) for re-entrant libc resolver calls.
  - Public APIs: `nft_getprotobynumber`, `nft_getprotobyname`, `nft_getservbyport`.
  - Compile-time feature switches: `HAVE_DECL_GETPROTOBYNUMBER_R`, `HAVE_DECL_GETPROTOBYNAME_R`, `HAVE_DECL_GETSERVBYPORT_R`.
- **Dependencies**: libc netdb APIs (`getproto*`, `getserv*`), fallback non-`_r` calls.
- **Integration role**: Utility layer used by parser/printers to normalize human-friendly protocol/service names.
- **Risks / edge cases**:
  - Fallback non-`_r` functions are not thread-safe on some libcs.
  - `port` must be in expected byte order for `getservbyport` callers.
  - Name buffer length enforcement is strict; returns `false` on truncation.
- **Study notes**:
  - Confirm caller expectations for endian/format when resolving services.
  - Useful as compatibility shim across libc variants.

### FILE: `sources/base-system/nftables/src/nftutils.h`
- **Purpose**: Public declarations and size constants for `nftutils.c` resolver helpers.
- **Important symbols/config**:
  - `NFT_PROTONAME_MAXSIZE` and `NFT_SERVNAME_MAXSIZE` set large stack-friendly upper bounds.
  - Function prototypes for protocol/service lookups.
- **Dependencies**: `<stddef.h>` and external `bool` definition from project includes.
- **Integration role**: Shared header for modules needing safe protocol/service name conversion.
- **Risks / edge cases**:
  - Constants are intentionally overprovisioned, not protocol-spec-derived.
- **Study notes**:
  - Keep header and implementation macros/behavior aligned when extending lookup helpers.

### FILE: `sources/base-system/nftables/src/numgen.c`
- **Purpose**: Defines `numgen` expression behavior (incremental/random), printing, comparison, cloning, and userdata encode/decode.
- **Important symbols/config**:
  - `numgen_type[]` and `numgen_type_str()` for text rendering.
  - Udata keys: `NFTNL_UDATA_NUMGEN_*`.
  - Expr ops table: `numgen_expr_ops`.
  - Constructor: `numgen_expr_alloc(loc, type, mod, offset)`.
- **Dependencies**: expression/datatype core, libnftnl userdata parsing, GMP helpers (indirectly through project expr/data handling).
- **Integration role**: IR definition used by parser, optimizer comparisons (`EXPR_NUMGEN`), JSON output, and linearizer (`netlink_gen_numgen`).
- **Risks / edge cases**:
  - `build_udata` unconditionally returns success; no explicit put-failure propagation.
  - Parsed `type/mod/offset` are accepted as-is; semantic validation expected elsewhere.
- **Study notes**:
  - Round-trip path: parser alloc -> expr ops print/json/udata -> linearizer to netlink `numgen` expression.

### FILE: `sources/base-system/nftables/src/optimize.c`
- **Purpose**: Rule optimizer that merges compatible rules into sets/maps/concats to reduce rule count while preserving behavior.
- **Important symbols/config**:
  - `MAX_STMTS` (`32`) caps selector dimensions.
  - `optimize_ctx` statement matrix (`rule x statement-kind`).
  - Merge strategy enum: `MERGE_BY_VERDICT`, `MERGE_BY_NAT_MAP`, `MERGE_BY_NAT`.
  - Main pipeline: `chain_optimize()` and public entry `nft_optimize()`.
- **Dependencies**: parser IR (`rule/stmt/expr`), list operations, expr/stmt clone/free APIs, output/error printing.
- **Integration role**: Pre-apply transformation pass for `CMD_ADD` table rules (except hw-offload chains), influencing final emitted ruleset structure and performance.
- **Risks / edge cases**:
  - Complexity can grow quickly (multiple nested scans across rules/statements).
  - Hard cap at 32 statement types; overflow aborts optimization path.
  - Many unsupported forms are handled via sentinel `STMT_INVALID`, limiting optimization coverage.
  - Multiple `assert()` paths in merge helpers can terminate on unexpected AST shapes.
  - `rule_optimize_print()` mutates line buffers by inserting `'\0'` at newline boundaries.
- **Study notes**:
  - Understand equality predicates first (`__expr_cmp`, `__stmt_type_eq`, `rules_eq`).
  - Then trace merge builders (`merge_*`, `merge_concat_*`, NAT-specific merge functions).
  - Regression-sensitive area: verdict map/counter preservation and NAT family inference.

### FILE: `sources/base-system/nftables/src/osf.c`
- **Purpose**: Defines OS fingerprint (`osf`) expression semantics for printing, cloning, comparison, JSON hook, and allocation.
- **Important symbols/config**:
  - `osf_ttl_int_to_str()` maps ttl mode to CLI text (`loose`, `skip`).
  - `osf_expr_ops` wires type `EXPR_OSF` into expression framework.
  - `osf_expr_alloc()` uses `string_type` with length `NFT_OSF_MAXGENRELEN * BITS_PER_BYTE`.
- **Dependencies**: core expr APIs, JSON output support, OSF headers/constants.
- **Integration role**: Frontend expression definition used by parser/printer and linearizer (`netlink_gen_osf`).
- **Risks / edge cases**:
  - Udata handlers are effectively stubs: build writes nothing; parse returns zeroed ttl/flags expression.
  - Potential loss of fidelity for userdata round-trips involving OSF-specific fields.
- **Study notes**:
  - Cross-check with `nfnl_osf.c`: one defines runtime match expression; the other manages kernel fingerprint database.

### FILE: `sources/base-system/nftables/src/owner.c`
- **Purpose**: Best-effort attribution of a netlink portid to process name via `/proc/net/netlink` + `/proc/<pid>/fd` socket inode matching.
- **Important symbols/config**:
  - Public API: `get_progname(uint32_t portid)`.
  - Helpers: `pid2name()`, `portid2name()`, `name_by_portid()`.
  - Caches last `(portid, inode) -> program` with static variables.
- **Dependencies**: Linux `/proc` layout, `dirent`, `readlink`, `NETLINK_NETFILTER`.
- **Integration role**: Diagnostic/UX aid for identifying peers/processes behind netlink interactions.
- **Risks / edge cases**:
  - Linux-specific and permission/race sensitive (process exits, fd churn).
  - Uses GNU `%m` scanf allocation extension (portability concern).
  - Static cache and returned pointer lifetime are not thread-safe.
  - `portid2name` does inode-based fd matching; accuracy depends on `/proc/net/netlink` correctness and timing.
- **Study notes**:
  - Treat as heuristic debugging helper, not authoritative identity verification.
  - Validate behavior in containerized/restricted `/proc` environments.

