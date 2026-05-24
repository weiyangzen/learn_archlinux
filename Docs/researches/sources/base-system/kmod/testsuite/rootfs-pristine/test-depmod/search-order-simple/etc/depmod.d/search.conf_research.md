# Research: sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/search-order-simple/etc/depmod.d/search.conf

Source group: `group-003507-7b78c4bee435`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/search-order-simple/etc/depmod.d/search.conf`

**Purpose**
- Defines module directory search precedence for a `depmod` test fixture (`search-order-simple`).
- Used to validate that `depmod` honors explicit `search` order when resolving module metadata.

**Important symbols / configuration**
- `search updates built-in`
- `search`: depmod config directive for directory priority.
- `updates`: checked first.
- `built-in`: checked after `updates`.

**Dependencies**
- Parsed by `depmod` via `depmod.d` config loading.
- Depends on test rootfs layout containing matching module trees (at least `updates` and built-in module metadata context).

**Integration role**
- Acts as a minimal, deterministic input in kmod testsuite behavior checks for search precedence.
- Likely paired with expected-output assertions in this test scenario to confirm override behavior (`updates` before built-in definitions).

**Risks / edge cases**
- Very terse config: if fixture directories are missing or renamed, test meaning degrades or fails ambiguously.
- Search-order behavior can be affected by additional config files if test isolation is incomplete.

**Study notes**
- This file is intentionally minimal; significance is entirely in directive order.
- Useful anchor when tracing depmod precedence bugs/regressions in module resolution.

