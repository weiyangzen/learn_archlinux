# Research: sources/base-system/glibc/sysdeps/aarch64/sys/ifunc.h

Source group: `group-002634-31606f80a1c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/aarch64/sys/ifunc.h`

**Purpose**
- Defines AArch64-specific ABI helpers for GNU `ifunc` resolvers in glibc.
- Standardizes how resolver code reads hardware capability (`HWCAP`) bits from resolver arguments, including extended capability words (`AT_HWCAP2..4`).

**Important symbols / configuration**
- `_IFUNC_ARG_HWCAP` (`1ULL << 62`): flag in resolver arg0 indicating arg1 points to a HWCAP buffer.
- `_IFUNC_HWCAP_MAX` (`4`): current max supported HWCAP elements.
- `struct __ifunc_arg_t` / `typedef __ifunc_arg_t`: versionable layout with `_size`, `_hwcap`, `_hwcap2`, `_hwcap3`, `_hwcap4`.
- HWCAP IDs enum:
  - `_IFUNC_ARG_AT_HWCAP = 1`
  - `_IFUNC_ARG_AT_HWCAP2 = 2`
  - `_IFUNC_ARG_AT_HWCAP3 = 3`
  - `_IFUNC_ARG_AT_HWCAP4 = 4`
- Inline helper `__ifunc_hwcap(id, arg0, arg1)`:
  - If `_IFUNC_ARG_HWCAP` set, bounds-checks via `arg1[0]` (`size`) then returns `arg1[id]`.
  - Fallback path (legacy/single-word): returns `arg0` only for `id == 1`.

**Dependencies**
- Includes `<sys/cdefs.h>` for `__glibc_likely` and compiler attribute/macros.
- Relies on ELF ifunc resolver calling convention on AArch64 (`ElfW(Addr) resolver(uint64_t, ...)`).
- Coupled to Linux auxv semantic names (`AT_HWCAP*`) by convention, though represented here as numeric IDs.

**Integration role**
- Shared utility header for AArch64 resolver implementations choosing optimized code paths based on CPU features.
- Supports forward-compatible growth by embedding struct size and requiring runtime bounds checks before accessing newer HWCAP slots.

**Risks / pitfalls**
- Resolver code that ignores `_size`/bounds can read past provided data for newer IDs.
- Passing unsupported `id` returns `0`; callers must treat `0` as “feature unavailable/unknown.”
- Legacy mode (`_IFUNC_ARG_HWCAP` not set) only exposes primary HWCAP (`id 1`), so code expecting `HWCAP2+` must handle absence.
- Typo in comment (“doesn't much”) is non-functional but indicates doc polish issue only.

**Study notes**
- Key behavioral split: “new ABI path with buffer” vs “compat path with arg0 only.”
- `id` is intentionally 1-based so offset math aligns with layout (`size` at index 0, capability words from index 1).
- Good follow-up reading targets: AArch64 glibc ifunc resolvers using `__ifunc_hwcap`, and where loader populates arg0/arg1 at relocation time.

