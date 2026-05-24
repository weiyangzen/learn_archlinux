# Research: sources/base-system/iproute2/tc/f_matchall.c

Source group: `group-003357-9c697fe0be84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/tc/.gitignore`
- **Purpose:** Ignore generated parser/lexer artifacts and built `tc` binary in `tc/`.
- **Important symbols/config:** `*.tab.c`, `*.tab.h`, `*.lex.c`, `*.output`, `tc`.
- **Dependencies:** Tied to yacc/flex generation flow in `Makefile`.
- **Integration role:** Keeps source tree clean across parser regeneration/builds.
- **Risks:** Missing ignore for new generated files can dirty working trees.
- **Study notes:** Cross-check with `clean` target and parser rules in `Makefile`.

## `sources/base-system/iproute2/tc/Makefile`
- **Purpose:** Build/install logic for `tc`, its static lib, and classifier/action/ematch modules.
- **Important symbols/config:** `TCOBJ`, `TCMODULES`, `TCLIB`, `SHARED_LIBS`, `TC_CONFIG_XT`, `TC_CONFIG_IPSET`.
- **Dependencies:** `../config.mk`, `libnetlink`, `flex`, `yacc`, optional `xtables` via `pkg-config`.
- **Integration role:** Central composition point for all `tc` frontend features.
- **Risks:** Feature gating via `TC_CONFIG_*` can silently exclude modules; dynamic symbol handling differs when `SHARED_LIBS!=y`.
- **Study notes:** Review xtables conditional block and `static-syms.h` generation path for static builds.

## `sources/base-system/iproute2/tc/e_bpf.c`
- **Purpose:** `tc exec bpf` helper: import map FDs via UDS, optionally run command, debug trace, graft program into pinned map.
- **Important symbols/config:** `parse_bpf`, `bpf_recv_map_fds`, `bpf_graft_map`, env vars `BPF_NUM_MAPS` and `BPF_MAP<id>`.
- **Dependencies:** `bpf_util.h`, `bpf_elf.h`, `bpf_scm.h`, `execvpe`, process env.
- **Integration role:** Bridge between loader side and executor side for eBPF map FD handoff.
- **Risks:** FD/memory cleanup paths are nuanced; `execvpe` failure leaves runtime errors; requires valid UDS/file permissions.
- **Study notes:** Trace `import`/`run` argument transitions and env array construction.

## `sources/base-system/iproute2/tc/em_canid.c`
- **Purpose:** Ematch plugin for matching CAN IDs/masks (`sff`/`eff`).
- **Important symbols/config:** `EM_CANID_RULES_MAX`, `canid_parse_rule`, `canid_parse_eopt`, `can_filter` array serialization.
- **Dependencies:** Linux CAN headers, ematch framework (`m_ematch.h`), netlink raw append helpers.
- **Integration role:** Encodes CAN filter list into ematch payload for kernel classifier use.
- **Risks:** Realloc path does not explicitly handle NULL return; hard cap tied to netlink message size assumptions.
- **Study notes:** Validate mask semantics (`CAN_EFF_FLAG` always ORed into mask) during decode/print.

## `sources/base-system/iproute2/tc/em_cmp.c`
- **Purpose:** Ematch for scalar compare at packet offset (`eq|lt|gt`) with layer/mask/trans options.
- **Important symbols/config:** `tcf_em_cmp`, alignment modes `u8/u16/u32`, `TCF_EM_CMP_TRANS`.
- **Dependencies:** `linux/tc_ematch/tc_em_cmp.h`, common bstr parsing and layer parser.
- **Integration role:** Generic typed compare primitive used in ematch trees.
- **Risks:** Casts from `unsigned long` to smaller fields can truncate; user-facing error has one mislabeled string (`nbyte`).
- **Study notes:** Focus on required fields enforcement (`offset` and `value`).

## `sources/base-system/iproute2/tc/em_ipset.c`
- **Purpose:** Ematch against netfilter ipset membership.
- **Important symbols/config:** `get_set_byname/get_set_byid`, `parse_dirs` (`src|dst` list), compatibility shims for missing ipset userspace defs.
- **Dependencies:** `xtables`, `xt_set`, ipset getsockopt API (`SO_IP_SET`).
- **Integration role:** Resolves set name→kernel index at parse time; reverse-resolves for print.
- **Risks:** Runtime depends on kernel/userspace ipset ABI compatibility and privileges to query socket options.
- **Study notes:** Understand fallback definitions guarded by `#ifndef IPSET_INVALID_ID`.

## `sources/base-system/iproute2/tc/em_ipt.c`
- **Purpose:** Ematch wrapper around xtables match modules (IPv4/IPv6).
- **Important symbols/config:** `em_ipt_parse_eopt_argv`, `xtables_init_all`, dynamic options transform via `xtables_options_xfrm`.
- **Dependencies:** `xtables`, kernel `tc_em_ipt` attrs, getopt_long parsing.
- **Integration role:** Lets tc ematch reuse iptables-style `-m <match>` parsers and payload format.
- **Risks:** Tight coupling to xtables API/version behavior; option parsing statefulness (`getopt`) sensitive to argv layout.
- **Study notes:** Track `nfproto` handling and hook derivation (`ingress` vs `postrouting`).

## `sources/base-system/iproute2/tc/em_meta.c`
- **Purpose:** Metadata ematch (packet/socket/system metadata vs value/metadata comparisons).
- **Important symbols/config:** `meta_table`, `parse_object`, compatibility/type adoption logic, `list` mode.
- **Dependencies:** `tc_em_meta` kernel ABI, bstr parser, rtattr helpers.
- **Integration role:** Flexible ematch that references many metadata IDs across subsystems.
- **Risks:** Compatibility logic is complex; some string handling loops are subtle; malformed TLVs can break print path.
- **Study notes:** Map `kind` bit layout (`TYPE<<12 | ID`) and lvalue/rvalue negotiation rules.

## `sources/base-system/iproute2/tc/em_nbyte.c`
- **Purpose:** Byte-sequence ematch at specified offset/layer.
- **Important symbols/config:** `tcf_em_nbyte` header plus raw needle payload.
- **Dependencies:** `tc_em_nbyte` ABI, bstr string tokenization.
- **Integration role:** Literal signature matching primitive in ematch expressions.
- **Risks:** Offset required; payload length validated only against provided blob size on print.
- **Study notes:** Review quoted-string processing path from lexer (`emp_ematch.l`) to `needle->data`.

## `sources/base-system/iproute2/tc/em_u32.c`
- **Purpose:** U32 ematch parser/formatter for masked comparisons at offsets.
- **Important symbols/config:** alignment normalization, `nexthdr+` support via `offmask=-1`, `tc_u32_key`.
- **Dependencies:** ematch core and tc u32 key structure semantics.
- **Integration role:** Compact ematch form paralleling u32 classifier matching logic.
- **Risks:** Alignment transforms can surprise users; strict 4-byte alignment enforcement after normalization.
- **Study notes:** Follow key/mask shifting rules for `u8`/`u16` carefully.

## `sources/base-system/iproute2/tc/emp_ematch.l`
- **Purpose:** Flex lexer for ematch expression language.
- **Important symbols/config:** custom `YY_INPUT` over `ematch_argv`, tokenization of `AND|OR|NOT`, quoted string escape decoding.
- **Dependencies:** generated yacc header `emp_ematch.tab.h`, `m_ematch` bstr allocators.
- **Integration role:** Converts CLI token stream into grammar tokens for ematch AST build.
- **Risks:** `strbuf` grows via realloc without failure checks; relies on NUL-terminated argv chunks.
- **Study notes:** Escape handling includes octal/hex and C escapes; invalid octal paths return lexer `ERROR`.

## `sources/base-system/iproute2/tc/emp_ematch.y`
- **Purpose:** Yacc grammar for boolean ematch tree parsing.
- **Important symbols/config:** `expr`, `match`, `relation`, `invert`; constructs linked `struct ematch`.
- **Dependencies:** lexer above, `new_ematch`, global `ematch_root`, `ematch_err`.
- **Integration role:** Produces internal ematch AST used by `parse_ematch()` callers.
- **Risks:** Error handling is minimal (`yyerror` strdup only); malformed trailing input accepted via `expr error` rule.
- **Study notes:** Operator precedence is right-associative (`%right AND OR`), verify intended semantics.

## `sources/base-system/iproute2/tc/f_basic.c`
- **Purpose:** Parser/printer for `basic` classifier options.
- **Important symbols/config:** accepts `match`, `classid/flowid`, `action`, `police`.
- **Dependencies:** ematch parser, action/police parsers, tc netlink attrs (`TCA_BASIC_*`).
- **Integration role:** Frontend glue for configuring kernel basic classifier.
- **Risks:** Handle parsing via `strtol` with only range sentinel checks; unknown args hard-fail.
- **Study notes:** Options are nested under `TCA_OPTIONS`; print path mirrors parse attrs.

## `sources/base-system/iproute2/tc/f_bpf.c`
- **Purpose:** `bpf` classifier frontend for cBPF/eBPF load and attach.
- **Important symbols/config:** `bpf_parse_common`, `bpf_load_common`, flags `direct-action`, `skip_hw`, `skip_sw`.
- **Dependencies:** BPF utility stack, tc action/police parser, kernel `TCA_BPF_*` attrs.
- **Integration role:** Primary tc classifier path for BPF programs with optional map FD export.
- **Risks:** Argument mode auto-detection (`run` inferred) can be confusing; runtime failures from loader/verifier/hardware offload.
- **Study notes:** `skip_sw` sets `cfg.ifindex` before load for HW-only behavior.

## `sources/base-system/iproute2/tc/f_cgroup.c`
- **Purpose:** Parser/printer for `cgroup` classifier.
- **Important symbols/config:** supports `match`, `action`, `police`.
- **Dependencies:** ematch + action/police infrastructure, `TCA_CGROUP_*`.
- **Integration role:** Minimal wrapper around cgroup classifier netlink attrs.
- **Risks:** No explicit argc==0 early return before building options nest; behavior still valid but different from some peers.
- **Study notes:** Compare with `f_basic.c` to see shared parser pattern.

## `sources/base-system/iproute2/tc/f_flow.c`
- **Purpose:** `flow` classifier parser/printer for map/hash key-based classification.
- **Important symbols/config:** key bitmap parsing, bitops (`and/or/xor/rshift/addend`), `FLOW_MODE_MAP/HASH`.
- **Dependencies:** address parsing helpers, ematch/action/police modules, `TCA_FLOW_*`.
- **Integration role:** Implements legacy/classic flow hashing and class mapping policies.
- **Risks:** Mutates key list input string in place (`strchr`/NUL); mode/key count constraints can fail late.
- **Study notes:** Understand `transfer_bitop` composition semantics for mask/xor transformation.

## `sources/base-system/iproute2/tc/f_flower.c`
- **Purpose:** Full-featured `flower` classifier parser/printer with broad L2/L3/L4/tunnel/ct/MPLS matching.
- **Important symbols/config:** many helpers for typed/masked fields, nested encap options (`geneve/vxlan/erspan/gtp/pfcp`), ct state/labels, flags (`skip_sw/hw`, verbose).
- **Dependencies:** extensive kernel headers (`tc flower`, MPLS, PPP, VLAN), netlink attr helpers, protocol/name converters.
- **Integration role:** Main modern tc classifier for offload-friendly multi-protocol matching.
- **Risks:** Very large stateful parser; many field interdependencies (`eth_type`, `ip_proto`, VLAN depth, MPLS format old/new) and in-place token mutation (`strtok/strsep`).
- **Study notes:** Start with `flower_parse_opt` state machine, then read specific helper families (IP, ports, enc opts, print path symmetry).

## `sources/base-system/iproute2/tc/f_fw.c`
- **Purpose:** `fw` classifier frontend keyed by firewall mark with optional mask.
- **Important symbols/config:** `handle[/mask]`, `classid`, `indev`, `action/police`.
- **Dependencies:** tc class/action/police helpers, `TCA_FW_*`.
- **Integration role:** Connects netfilter mark semantics to tc classification.
- **Risks:** Mutates `handle` string at `/`; assumes writable argv buffer.
- **Study notes:** Print path shows JSON grouping for handle+mask.

## `sources/base-system/iproute2/tc/f_matchall.c`
- **Purpose:** Parser/printer for `matchall` classifier.
- **Important symbols/config:** supports `classid`, `action`, offload flags `skip_sw|skip_hw`.
- **Dependencies:** `TCA_MATCHALL_*`, action printer, stats (`tc_matchall_pcnt`).
- **Integration role:** Simple always-match classifier often combined with action chains.
- **Risks:** Explicitly rejects simultaneous `skip_sw` and `skip_hw`.
- **Study notes:** Hardware status bits (`IN_HW`, `NOT_IN_HW`) surfaced in print path.

## `sources/base-system/iproute2/tc/f_route.c`
- **Purpose:** `route` classifier frontend based on route realms/fromif.
- **Important symbols/config:** attrs `to`, `from`, `fromif`, `order`, synthesized default handle bits.
- **Dependencies:** realm name mapping (`rt_names`), interface map helpers, action/police.
- **Integration role:** Legacy classifier mapping route metadata to class/action.
- **Risks:** Bit-level handle synthesis can be opaque; order/handle interplay may surprise.
- **Study notes:** Track `fh` default (`0xFFFF8000`) and final override rules.

## `sources/base-system/iproute2/tc/f_u32.c`
- **Purpose:** Rich `u32` classifier parser/printer with protocol shortcuts and raw key packing.
- **Important symbols/config:** `pack_key{8,16,32}`, selector parsers (`ip/ip6/tcp/udp/icmp/ether/mark`), offsets/hash/sample/ht.
- **Dependencies:** tc u32 ABI (`tc_u32_sel`, `tc_u32_key`), address/proto utilities, action/police.
- **Integration role:** Core legacy classifier with flexible masked matching and hash tables.
- **Risks:** Complex parser with many mutable argc/argv paths; endian/alignment handling is easy to misuse.
- **Study notes:** Learn handle format (`htid:hash:node`) and how `nexthdr+` sets variable offset mode.

## `sources/base-system/iproute2/tc/m_action.c`
- **Purpose:** Global action framework: parse/manage/list/get/delete/flush tc actions and dynamic action modules.
- **Important symbols/config:** `action_list`, `get_action_kind` via `dlopen/dlsym`, `parse_action`, `do_action`.
- **Dependencies:** shared objects `m_<kind>.so`, rtnetlink request/response flow, JSON/print helpers.
- **Integration role:** Central dispatcher used by classifiers and `tc actions` command family.
- **Risks:** Dynamic loading fallback behavior (`gact`/`noact`) can mask missing modules; many command paths and nested attributes.
- **Study notes:** Follow netlink message construction in `tc_action_modify`, `tc_action_gd`, and dump/print pipeline.

## `sources/base-system/iproute2/tc/m_bpf.c`
- **Purpose:** BPF tc action module (`action bpf ...`) for cBPF/eBPF.
- **Important symbols/config:** `bpf_parse_and_load_common`, action parms (`tc_act_bpf`), optional map FD export.
- **Dependencies:** BPF utils, `TCA_ACT_BPF_*`, action-control parser.
- **Integration role:** Action-side counterpart to classifier-side `f_bpf.c`.
- **Risks:** Mixed parsing (`run` auto-detection) and control/index handling can be error-prone in complex command lines.
- **Study notes:** Compare callback attr IDs vs classifier module (`TCA_ACT_BPF_*` vs `TCA_BPF_*`).

## `sources/base-system/iproute2/tc/m_connmark.c`
- **Purpose:** Action to copy conntrack mark context (`connmark`) with optional zone.
- **Important symbols/config:** `tc_connmark`, `zone`, action control, index.
- **Dependencies:** kernel `tc_connmark` ABI and common action parse/print helpers.
- **Integration role:** Action module invoked through generic `m_action` framework.
- **Risks:** Minimal validation beyond numeric parsing.
- **Study notes:** Useful as a simple reference action module structure.

## `sources/base-system/iproute2/tc/m_csum.c`
- **Purpose:** Checksum-update action parser/printer.
- **Important symbols/config:** update flag set (`IPV4HDR`, `ICMP`, `IGMP`, `TCP`, `UDP`, `UDPLITE`, `SCTP`), default action `TC_ACT_OK`.
- **Dependencies:** `tc_csum` kernel ABI, action control parser.
- **Integration role:** Post-edit packet fixup action in tc pipeline.
- **Risks:** Empty update set rejected; token separators (`and|or|+`) ignored intentionally.
- **Study notes:** Observe user-facing synonyms (`iph|ip4h|ipv4h`) mapped to same flag.

## `sources/base-system/iproute2/tc/m_ct.c`
- **Purpose:** Connection-tracking action (`ct`) with clear/commit/force, zone, mark/label, NAT ranges, helper.
- **Important symbols/config:** `ct_action` bitmask (`TCA_CT_ACT_*`), nested NAT attrs for v4/v6 and ports.
- **Dependencies:** `tc_ct` kernel ABI, addr/proto parsers, action control parser.
- **Integration role:** Rich stateful action for conntrack/NAT integration in tc.
- **Risks:** Many semantic constraints enforced post-parse (e.g., `clear` exclusivity, NAT src/dst mutual exclusion, commit coupling).
- **Study notes:** Keep a truth table of valid `ct_action` combinations to avoid CLI confusion.

## `sources/base-system/iproute2/tc/m_ctinfo.c`
- **Purpose:** `ctinfo` action to restore DSCP/mark info from conntrack mark with optional zone.
- **Important symbols/config:** DSCP mask/statemask, cpmark mask, validation for mask overlap and DSCP contiguous 6-bit requirement.
- **Dependencies:** `tc_ctinfo` ABI, action control helpers.
- **Integration role:** Specialized action for metadata restoration policies in tc ingress/egress chains.
- **Risks:** Optional argument parsing for `cpmark`/masks is positional and can be misused.
- **Study notes:** Pay attention to DSCP mask validation (`ffs` + contiguous bits check).

