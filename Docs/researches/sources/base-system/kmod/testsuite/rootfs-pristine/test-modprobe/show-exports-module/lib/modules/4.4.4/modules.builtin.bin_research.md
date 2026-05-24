# Research: sources/base-system/kmod/testsuite/rootfs-pristine/test-modprobe/show-exports-module/lib/modules/4.4.4/modules.builtin.bin

Source group: `group-003574-d17eccbb8b71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/kmod/testsuite/rootfs-pristine/test-modprobe/show-exports-module/lib/modules/4.4.4/modules.alias`
- **Purpose:** Text alias index fixture; normally maps modalias patterns to modules.
- **Important symbols/config:** Only comment header present; no alias entries.
- **Dependencies:** Generated/consumed alongside other `modules.*` index files.
- **Integration role:** Represents a “no modaliases” case for this test rootfs.
- **Risks:** If tests assume alias presence, this empty content can mask alias-resolution regressions.
- **Study notes:** Compare with `modules.symbols` to see that symbol aliases are tested separately from modalias aliases.

## `sources/base-system/kmod/testsuite/rootfs-pristine/test-modprobe/show-exports-module/lib/modules/4.4.4/modules.alias.bin`
- **Purpose:** Binary cache form of alias data for fast lookup by libkmod tools.
- **Important symbols/config:** Opaque binary blob; no human-readable alias entries visible in provided chunk.
- **Dependencies:** Must be consistent with `modules.alias` and the expected binary format version.
- **Integration role:** Exercises binary-index parsing path (not only text parsing).
- **Risks:** Text/bin divergence can create non-reproducible behavior depending on which index loader is used.
- **Study notes:** Treat as generated artifact; avoid manual edits.

## `sources/base-system/kmod/testsuite/rootfs-pristine/test-modprobe/show-exports-module/lib/modules/4.4.4/modules.builtin.bin`
- **Purpose:** Binary index for built-in (non-loadable) kernel modules.
- **Important symbols/config:** Empty in provided content.
- **Dependencies:** Normally paired with `modules.builtin`/build metadata; here effectively absent.
- **Integration role:** Likely models a fixture where no built-in-module metadata is needed.
- **Risks:** Empty file semantics can vary (missing vs empty) if test harness doesn’t normalize.
- **Study notes:** Verify whether the test expects existence-only or meaningful contents.

## `sources/base-system/kmod/testsuite/rootfs-pristine/test-modprobe/show-exports-module/lib/modules/4.4.4/modules.dep`
- **Purpose:** Text dependency map for loadable modules.
- **Important symbols/config:**  
  - `kernel/mod-simple.ko:` no deps  
  - `kernel/mod-loop-b.ko:` no deps  
  - `kernel/mod-loop-a.ko: kernel/mod-loop-b.ko` one-way dep
- **Dependencies:** Defines load order expectations used by modprobe dependency resolution.
- **Integration role:** Minimal dependency graph for deterministic test behavior.
- **Risks:** Any mismatch with fixture `.ko` names/paths breaks resolution tests.
- **Study notes:** Despite names (`loop-a`/`loop-b`), file shows no cycle; only `a -> b`.

## `sources/base-system/kmod/testsuite/rootfs-pristine/test-modprobe/show-exports-module/lib/modules/4.4.4/modules.dep.bin`
- **Purpose:** Binary cache of module dependency map.
- **Important symbols/config:** Blob includes readable fragments referencing `mod-loop-a`, `mod-loop-b`, `mod-simple`.
- **Dependencies:** Must correspond to `modules.dep` entries and binary index format expectations.
- **Integration role:** Validates binary dependency index code path.
- **Risks:** Hand-edited or stale binary can silently contradict text dep file.
- **Study notes:** Use regeneration tooling in kmod workflow when changing deps fixtures.

## `sources/base-system/kmod/testsuite/rootfs-pristine/test-modprobe/show-exports-module/lib/modules/4.4.4/modules.devname`
- **Purpose:** Device-node trigger map for on-demand module loading.
- **Important symbols/config:** Comment only; no device-name mappings.
- **Dependencies:** Optional index; consumed when resolving device-triggered autoload.
- **Integration role:** Explicit “no devname triggers” fixture state.
- **Risks:** Can hide regressions in devname-trigger logic if this is the only fixture used.
- **Study notes:** Keep separate from alias/symbol-trigger tests to isolate behavior.

## `sources/base-system/kmod/testsuite/rootfs-pristine/test-modprobe/show-exports-module/lib/modules/4.4.4/modules.softdep`
- **Purpose:** Soft dependency metadata (pre/post module load hints).
- **Important symbols/config:** Comment only; no softdep rules.
- **Dependencies:** Optional supplement to hard deps in `modules.dep`.
- **Integration role:** Ensures this scenario has no softdep side effects.
- **Risks:** Missing softdeps may under-test real-world ordering edge cases.
- **Study notes:** Useful baseline fixture before adding complex softdep tests.

## `sources/base-system/kmod/testsuite/rootfs-pristine/test-modprobe/show-exports-module/lib/modules/4.4.4/modules.symbols`
- **Purpose:** Symbol alias map used by `symbol_request()` workflows.
- **Important symbols/config:**  
  - `alias symbol:printB mod_loop_b`  
  - `alias symbol:printA mod_loop_a`
- **Dependencies:** Relies on exported symbols from fixture modules and modprobe symbol lookup logic.
- **Integration role:** Core to this test scenario (`show-exports-module`), demonstrating symbol-to-module mapping.
- **Risks:** Symbol name/module name drift will break export-lookup expectations.
- **Study notes:** This is the primary non-empty semantic index in the group; likely central assertion target.

## `sources/base-system/kmod/testsuite/rootfs-pristine/test-modprobe/show-exports-module/lib/modules/4.4.4/modules.symbols.bin`
- **Purpose:** Binary cache of symbol alias mappings.
- **Important symbols/config:** Readable fragments show `mod_loop_a`, `mod_loop_b`, and `symbol:print...` tokens.
- **Dependencies:** Must stay aligned with `modules.symbols`; format compatibility matters for parser path.
- **Integration role:** Covers binary symbol-index lookup path in addition to text parsing.
- **Risks:** Inconsistent text/bin pairs can cause loader-path-dependent test outcomes.
- **Study notes:** Prefer regenerating from source metadata instead of manual binary edits.

