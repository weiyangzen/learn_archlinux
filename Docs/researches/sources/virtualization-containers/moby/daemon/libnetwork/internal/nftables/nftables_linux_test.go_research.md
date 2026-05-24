# Research: sources/virtualization-containers/moby/daemon/libnetwork/internal/nftables/nftables_linux_test.go

Source group: `group-032557-d1badb76b554`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/libnetwork/internal/nftables/nft_cgo_linux.go`

- **Purpose**: cgo-backed execution path for applying generated nft command buffers via `libnftables` (instead of shelling out to `nft`).
- **Important symbols/config**:
  - Build tag: `cgo && !static_build && !no_libnftables`.
  - `type nftHandle = *C.struct_nft_ctx` stored on `table`.
  - `newNftHandle()` initializes context and enables output/error buffering.
  - `(*table).nftApply(...)` calls `nft_run_cmd_from_buffer`, collects buffered stdout/stderr, returns formatted error on non-zero code.
  - `(*table).closeNftHandle()` frees native handle under `applyLock`.
- **Dependencies**: `libnftables` via pkg-config, cgo `unsafe`, containerd logger, OTEL tracing.
- **Integration role**: Implements the `table.nftApply`/`closeNftHandle` backend used by higher-level `Apply`/`Reload` logic in `nftables_linux.go`.
- **Risks**:
  - C string conversion copies full command buffer; large rulesets increase allocation pressure.
  - Native handle lifecycle correctness depends on strict lock discipline (`applyLock` comment is critical).
  - Error context only includes lib return code + stderr (no structured parse).
- **Study notes**: Compare behavior with exec backend for parity in stderr handling and namespace behavior.

## `sources/virtualization-containers/moby/daemon/libnetwork/internal/nftables/nft_exec_linux.go`

- **Purpose**: fallback execution path that runs `nft -f -` as a subprocess when cgo/libnftables is unavailable.
- **Important symbols/config**:
  - Build tag: `!cgo || static_build || no_libnftables`.
  - `type nftHandle = struct{}` (no persistent native state).
  - Rootless handling: if detached netns exists and current process not already in sandbox netns, wraps command with `nsenter`.
  - `lookPathNSEnter` cached via `sync.OnceValues`.
- **Dependencies**: `os/exec`, `io`, `strings`, rootless netns helper package, containerd log, OTEL.
- **Integration role**: Alternative implementation of `table.nftApply`; keeps upper layers backend-agnostic.
- **Risks**:
  - Reads stdout then stderr sequentially; very large output on one stream could theoretically block.
  - Depends on runtime presence of `nft` and potentially `nsenter`.
  - Subprocess overhead vs cgo path.
- **Study notes**: Validate rootless `nsenter` argument format (`-n<detachedNetNS>`) against expected output of `DetachedNetNS()`.

## `sources/virtualization-containers/moby/daemon/libnetwork/internal/nftables/nftables_linux.go`

- **Purpose**: core in-memory model + transactional-ish API for managing one nft table (chains, rules, sets, verdict maps), rendering commands via templates, and applying atomically through backend.
- **Important symbols/config**:
  - Global init: `Enable()`, `Enabled()`, `Disable()`, `nftPath`, `enableOnce`.
  - Object model: `Table` wrapper over internal `table`; `Obj` interface with `create/delete`.
  - Change accumulator: `Modifier` with command list, `Create/Delete`, `Reverse`.
  - Synchronization: `table.applyLock` guards state mutation and backend apply.
  - Rendering: `incrementalUpdateTemplText` and `reloadTemplText`.
  - Recovery: `Apply` attempts `reload()` if incremental apply fails.
  - State bookkeeping: `MustFlush`, `DeleteCommands`, per-object `AddedElements/DeletedElements`, `updatesApplied()`.
  - Rule ordering: `RuleGroup` plus sorted iteration in `chain.Rules()`.
- **Dependencies**: `text/template`, `bytes`, `slices`, `iter`, `runtime` (caller location for diagnostics), containerd log.
- **Integration role**: Main nft abstraction used by libnetwork; isolates callers from raw nft syntax while staying close to native semantics.
- **Risks**:
  - Not fully declarative/reconciler-based; correctness relies on internal model remaining in sync with host state.
  - Known limited validation scope (syntax/refs often fail only at apply-time).
  - Rollback is in-memory command rollback, not guaranteed host-level transaction if nft partially changed before failure.
  - `Enable()` uses process-global mutable state; tests must reset with `Disable()`.
- **Study notes**:
  - Read template steps carefully; flush/create/delete ordering is key to idempotence and recovery behavior.
  - Caller file/line tracking in `Modifier` is useful for tracing invalid command construction upstream.

## `sources/virtualization-containers/moby/daemon/libnetwork/internal/nftables/nftables_linux_test.go`

- **Purpose**: integration-heavy validation of nftables package behavior against real `nft` in isolated netns, with golden outputs.
- **Important symbols/config**:
  - `testSetup()` enforces `Enable()`, skips locally if `nft` missing (unless `CI`), sets up netns context, resets globals via `Disable()`.
  - Helpers:
    - `applyAndCheck(...)`: apply modifier, run `nft list table`, compare with golden.
    - `reloadAndCheck(...)`: force reload path and verify.
  - Coverage areas:
    - Table creation, chain/base-chain/rule lifecycle.
    - Rule group ordering.
    - `IgnoreExist` semantics and rollback interaction.
    - VMap/set create-delete and reverse behavior.
    - Explicit `Reload()` and implicit recovery after missing underlying table.
    - Broad validation/error matrix (`TestValidation`).
- **Dependencies**: `gotest.tools` (`assert`, `cmp`, `golden`, `icmd`), `netnsutils`.
- **Integration role**: Guards command rendering + backend execution contract and protects against regressions in ordering/rollback semantics.
- **Risks**:
  - Requires host capabilities (`nft`, privileged netns operations), so environment-sensitive.
  - Golden tests can become brittle with nft output formatting/version differences.
  - In `TestIgnoreExist`, `tbl.Apply(..., tm)` is used where `tmErr` seems intended; test still may fail as expected, but intent/readability risk.
- **Study notes**: Start with `TestValidation` to understand expected invariants; then map each invariant back to `create/delete` implementations in `nftables_linux.go`.

