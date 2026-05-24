# Research: sources/base-system/iproute2/examples/bpf/bpf_map_in_map.c

Source group: `group-003319-383e4d48adae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iproute2/examples/bpf/README`
- **Purpose**: Index of toy eBPF classifier examples in `iproute2` for learning map definitions, sharing, tail calls, and runtime behavior changes.
- **Important symbols/configuration**:
  - Distinguishes **BTF-style map definitions** (preferred) vs **legacy `struct bpf_elf_map`** definitions.
  - Lists example files by feature area: graft/tail-call behavior, shared maps, map-in-map.
- **Dependencies**: Implies use of `tc` BPF loader workflow and kernel eBPF support; references source files in same examples tree.
- **Integration role**: Orientation document for developers choosing which sample to study/run; establishes migration guidance toward BTF map style.
- **Risks**:
  - Learners may follow legacy examples despite explicit “not recommended” note.
  - Terminology is brief; does not explain compatibility constraints by kernel/libbpf version.
- **Study notes**:
  - Start with non-legacy files first.
  - Use legacy folder only to understand historical loader/map APIs and migration differences.

### `sources/base-system/iproute2/examples/bpf/bpf_graft.c`
- **Purpose**: Demonstrates runtime classifier behavior switching via **`BPF_MAP_TYPE_PROG_ARRAY` tail calls** (“grafting” different program sections into slot 0).
- **Important symbols/configuration**:
  - `jmp_tc` map: prog array, `max_entries=1`, `LIBBPF_PIN_BY_NAME`.
  - Sections:
    - `cls_entry` (`__section_cls_entry`): does `tail_call(skb, &jmp_tc, 0)` then falls through.
    - `cls_aaa` / `cls_bbb`: alternative tail-call targets, emit trace text and return `TC_H_MAKE(1, 42|43)`.
  - `BPF_LICENSE("GPL")` required for helper availability/loader acceptance.
- **Dependencies**:
  - `../../include/bpf_api.h` macros/helpers (`__section`, `tail_call`, `printt`, return constants).
  - `tc` userspace commands (`tc filter`, `tc exec bpf graft`, `tc exec bpf dbg`) shown in comments.
- **Integration role**: Example of hot-swapping behavior without reattaching entry program; useful for staged updates/policy toggles.
- **Risks**:
  - If slot 0 empty or tail call fails, control falls through (`BPF_H_DEFAULT`), which may be unintended in production.
  - Program-array key/index management errors can silently alter behavior.
  - Debug printing is noisy and not production-grade.
- **Study notes**:
  - Observe fallback first, then graft `aaa`, then atomically replace with `bbb`.
  - Compare return code/classid changes (`42` vs `43`) to confirm live switch.

### `sources/base-system/iproute2/examples/bpf/bpf_map_in_map.c`
- **Purpose**: Shows **map-in-map** usage with an `ARRAY_OF_MAPS` outer map pointing to an inner array map shared across hooks.
- **Important symbols/configuration**:
  - `map_inner`: `BPF_MAP_TYPE_ARRAY`, one entry.
  - `map_outer`: `BPF_MAP_TYPE_ARRAY_OF_MAPS`, pinned by name, preinitialized `.values[0] = &map_inner`.
  - `emain` (egress): resolves inner map then increments value via `lock_xadd`.
  - `imain` (ingress): resolves same inner map then prints current value.
- **Dependencies**:
  - `bpf_api.h` helper wrappers and section macros.
  - Kernel support for map-in-map types.
- **Integration role**: Teaches indirection pattern for dynamic map set selection and cross-path shared state.
- **Risks**:
  - Type naming mismatch in code (`struct bpf_elf_map *map_inner`) vs BTF style may confuse readers; likely compatibility typedef behavior in headers.
  - Single key (`0`) and single entry hide boundary/error cases.
  - Reliance on tracing output for visibility, not robust telemetry.
- **Study notes**:
  - Key learning is two-step lookup: outer map -> inner map -> value.
  - Compare with `bpf_shared.c`: this sample adds one level of indirection for extensibility.

### `sources/base-system/iproute2/examples/bpf/bpf_shared.c`
- **Purpose**: Minimal demonstration that ingress and egress sections in one object can share one pinned map instance.
- **Important symbols/configuration**:
  - `map_sh`: single-entry `BPF_MAP_TYPE_ARRAY`, `LIBBPF_PIN_BY_NAME`.
  - `emain` increments `map_sh[0]` atomically.
  - `imain` reads/prints `map_sh[0]`.
  - Comment explains pinning namespace semantics (`PIN_OBJECT_NS`/`PIN_GLOBAL_NS`/`PIN_NONE`) conceptually, though code uses libbpf pin-by-name.
- **Dependencies**:
  - `bpf_api.h`, `tc` attach commands for `egress` and `ingress`.
  - Map pinning behavior via loader/libbpf and bpffs conventions.
- **Integration role**: Baseline sample for shared state across hooks; foundational before map-in-map/tail-call examples.
- **Risks**:
  - Namespace terminology in comments may reflect older loader semantics and can confuse with current libbpf flags.
  - `PIN_NONE` behavior can surprise users by creating separate map instances per load/attach path.
- **Study notes**:
  - Validate sharing by generating egress traffic and watching ingress print increasing values.
  - Use as a control experiment before testing more complex sharing models.

