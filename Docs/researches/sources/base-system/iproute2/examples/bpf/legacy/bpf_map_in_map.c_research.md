# Research: sources/base-system/iproute2/examples/bpf/legacy/bpf_map_in_map.c

Source group: `group-003320-0c4b42220835`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iproute2/examples/bpf/legacy/bpf_cyclic.c`

**Purpose**
Demonstrates a deliberate tail-call cycle to exercise kernel/runtime loop bounds and tail-call safety behavior in tc classifier direct-action mode.

**Important symbols / configuration**
- `JMP_MAP_ID = 0xabccba`: map/program ID used by `__section_tail`.
- `jmp_tc`: `BPF_MAP_TYPE_PROG_ARRAY`, `PIN_OBJECT_NS`, `max_elem=1`.
- `cls_loop` (`__section_tail(JMP_MAP_ID, 0)`): increments `skb->cb[0]`, prints, tail-calls slot 0 again, then fallback sets `tc_classid` and returns `TC_ACT_OK`.
- `cls_entry`: entry classifier; tail-calls and on miss/failure returns `TC_ACT_SHOT`.

**Dependencies**
- `bpf_api.h` macros/helpers: `__section_maps`, `__section_tail`, `__section_cls_entry`, `tail_call`, `printt`.
- tc loader semantics for populating `PROG_ARRAY` entries.

**Integration role**
Acts as a stress/behavior example for tc+BPF tail-call chaining and fallback paths when tail calls stop succeeding.

**Risks**
- Can cause repeated execution until kernel tail-call limit is hit; easy to misread as infinite loop.
- Action mismatch (`TC_ACT_OK` in loop fallback vs `TC_ACT_SHOT` in entry fallback) may create surprising packet behavior when map population changes.

**Study notes**
Track how control returns after failed tail call; compare observed `skb->cb[0]` increments to expected kernel tail-call limit behavior.

---

## FILE: `sources/base-system/iproute2/examples/bpf/legacy/bpf_graft.c`

**Purpose**
Shows runtime behavior switching by grafting/replacing tail-call targets in a `PROG_ARRAY` without reattaching the top-level classifier.

**Important symbols / configuration**
- `jmp_tc`: `BPF_MAP_TYPE_PROG_ARRAY`, `PIN_GLOBAL_NS`, one slot.
- `cls_aaa` (`section "aaa"`): prints `"aaa"`, returns classid `1:42`.
- `cls_bbb` (`section "bbb"`): prints `"bbb"`, returns classid `1:43`.
- `cls_entry`: tail-call slot 0; if empty/fail, prints `"fallthrough"` and returns `BPF_H_DEFAULT`.

**Dependencies**
- `tc exec bpf graft` userspace command updates map slot atomically.
- `printt` + `tc exec bpf dbg` tracing workflow.
- Shared/global pinning namespace for map persistence and external mutation.

**Integration role**
Reference pattern for hot-swapping classifier subprograms via pinned `PROG_ARRAY` entries.

**Risks**
- Empty slot yields fallback behavior; production logic must define safe default.
- Global pinning can create cross-object interference if names/handles collide.
- Return-style differences (classid return vs default) can alter qdisc classification unexpectedly.

**Study notes**
Good minimal example of control-plane/data-plane split: attach once, mutate jump table at runtime.

---

## FILE: `sources/base-system/iproute2/examples/bpf/legacy/bpf_map_in_map.c`

**Purpose**
Demonstrates map-in-map (`ARRAY_OF_MAPS`) usage with shared inner map state across ingress/egress programs.

**Important symbols / configuration**
- `MAP_INNER_ID = 42`.
- `map_inner`: template/inner `BPF_MAP_TYPE_ARRAY`, `id=MAP_INNER_ID`, `inner_idx=0`, pinned global.
- `map_outer`: `BPF_MAP_TYPE_ARRAY_OF_MAPS`, `inner_id=MAP_INNER_ID`, pinned global.
- `emain` (`egress`): lookup outer[0] -> inner[0], `lock_xadd`.
- `imain` (`ingress`): same lookup chain, prints value.

**Dependencies**
- Kernel support for map-in-map types.
- Loader understanding of `inner_id`/`inner_idx` metadata in legacy map definitions.
- Helper `map_lookup_elem`, atomic `lock_xadd`.

**Integration role**
Example of indirection-based shared state layout for advanced policies (e.g., per-tenant map fanout patterns).

**Risks**
- Loader/kernel compatibility issues are common for legacy map-in-map declarations.
- Type confusion risk in legacy C style (`struct bpf_elf_map *` as lookup result) if ported without care.
- Global pinning implies lifecycle/cleanup coordination across objects.

**Study notes**
Compare this to single-map sharing examples to understand when indirection is worth complexity.

---

## FILE: `sources/base-system/iproute2/examples/bpf/legacy/bpf_shared.c`

**Purpose**
Minimal demonstration of map pinning scope and sharing semantics between ingress and egress sections in one object.

**Important symbols / configuration**
- `map_sh`: `BPF_MAP_TYPE_ARRAY`, `max_elem=1`, pinning set to `PIN_OBJECT_NS` (comment explains `PIN_GLOBAL_NS` and `PIN_NONE` alternatives).
- `emain`: increments shared counter.
- `imain`: reads/prints shared counter.

**Dependencies**
- Shared map resolution by tc loader according to pinning mode.
- `map_lookup_elem`, `lock_xadd`, `printt`.

**Integration role**
Baseline teaching file for map lifecycle and namespace scope choices before introducing map-in-map or tail-call graphs.

**Risks**
- Pinning mode mistakes change sharing/isolation behavior dramatically.
- `PIN_NONE` can silently create per-attach instances, breaking assumptions about shared counters.

**Study notes**
Use this as the canonical “pinning semantics” reference when reading other legacy examples.

---

## FILE: `sources/base-system/iproute2/examples/bpf/legacy/bpf_tailcall.c`

**Purpose**
Comprehensive tail-call demo: entry dispatch, nested tail calls across two program arrays, shared state map, and fallback behavior.

**Important symbols / configuration**
- Constants: `ENTRY_INIT=3`, `ENTRY_0=0`, `ENTRY_1=1`, `MAX_JMP_SIZE=2`, map IDs `FOO=42`, `BAR=43`.
- `jmp_tc` (`FOO`): `PROG_ARRAY` with two entries for `cls_case1/cls_case2`.
- `jmp_ex` (`BAR`): `PROG_ARRAY` for exit stage (`cls_exit`).
- `map_sh`: shared counter map.
- `cls_entry`: increments map value, sets `skb->cb[0]=ENTRY_INIT`, dispatches by `skb->hash & 1`.
- `cls_case2`: logs then tail-calls back to `jmp_tc[0]` (nested hop).
- `cls_case1`: logs then tail-calls `jmp_ex[0]`.
- `cls_exit`: terminal log and return.
- Entry fallback prints `"fallthrough"`.

**Dependencies**
- tc loader auto-population of `__section_tail(id, slot)` programs into `PROG_ARRAY`s.
- skb control buffer (`skb->cb[]`) for state transfer between programs.
- `map_lookup_elem`, `tail_call`, `printt`, `lock_xadd`.

**Integration role**
Serves as a full control-flow template for modular classifier pipelines with runtime-replaceable stages.

**Risks**
- If jump tables are not populated as expected, execution drops into fallthrough path.
- Shared `skb->cb` contract is implicit; slot misuse across programs can corrupt logic.
- Tail-call depth/limit constraints can truncate intended paths.

**Study notes**
Map the call graph explicitly (`entry -> case1/case2 -> case1 -> exit`) and track `skb->cb[0]` transitions to understand inter-program state passing.

