# Research: sources/virtualization-containers/qemu/scripts/qmp/qmp-shell-wrap

Source group: `group-036638-e996529a3576`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/scripts/qmp/qemu-ga-client`
- **Purpose**: Compatibility stub; blocks use of in-tree script path and redirects users to generated runtime wrapper.
- **Important symbols/config**: `print(..., file=sys.stderr)` emits migration message; `sys.exit(1)` enforces hard failure.
- **Dependencies**: Python 3, `sys`.
- **Integration role**: Acts as a guardrail in source tree so tooling/users invoke `$builddir/run qemu-ga-client [...]` after `configure`.
- **Risks**: Any automation still calling this path will fail non-zero; may break legacy scripts/CI if not migrated.
- **Study notes**: Real implementation is no longer here; inspect build outputs/runtime wrappers to study actual behavior.

### `sources/virtualization-containers/qemu/scripts/qmp/qmp`
- **Purpose**: Tombstone script for deprecated `qmp`; explicitly states removal in favor of `qmp-shell`.
- **Important symbols/config**: Multi-line stderr message documenting rationale (duplication/divergent syntax); `sys.exit(1)`.
- **Dependencies**: Python 3, `sys`.
- **Integration role**: Prevents accidental use of removed interface and communicates preferred alternatives (`qmp-shell`, `socat`, raw JSON over stdio).
- **Risks**: Legacy workflows relying on old `qmp` command are hard-broken; requires migration.
- **Study notes**: This file is policy/documentation-by-failure, not functional QMP code.

### `sources/virtualization-containers/qemu/scripts/qmp/qmp-shell`
- **Purpose**: Source-tree redirect stub for `qmp-shell`.
- **Important symbols/config**: stderr migration message to `$builddir/run qmp-shell [...]`; `sys.exit(1)`.
- **Dependencies**: Python 3, `sys`.
- **Integration role**: Enforces post-configure invocation path from build dir.
- **Risks**: Direct source-path execution fails; environment/setup assumptions in downstream scripts must be updated.
- **Study notes**: Functional script lives in build-generated location.

### `sources/virtualization-containers/qemu/scripts/qmp/qmp-shell-wrap`
- **Purpose**: Redirect/fail-fast stub for `qmp-shell-wrap`.
- **Important symbols/config**: stderr move notice; exit status `1`.
- **Dependencies**: Python 3, `sys`.
- **Integration role**: Keeps source tree as pointer to build-time runnable entrypoint.
- **Risks**: Old hardcoded path usage breaks immediately.
- **Study notes**: Investigate `$builddir/run qmp-shell-wrap` for operational logic.

### `sources/virtualization-containers/qemu/scripts/qmp/qom-fuse`
- **Purpose**: Relocation stub for `qom-fuse`.
- **Important symbols/config**: Message instructing `$builddir/run qom-fuse [...]`; forced failure via `sys.exit(1)`.
- **Dependencies**: Python 3, `sys`.
- **Integration role**: Migration boundary between source layout and configured build artifacts.
- **Risks**: Non-migrated invocations fail; may appear as “tool missing” unless stderr is captured.
- **Study notes**: Real QOM/FUSE behavior must be studied in generated script path.

### `sources/virtualization-containers/qemu/scripts/qmp/qom-get`
- **Purpose**: Redirect stub for `qom-get`.
- **Important symbols/config**: stderr “script has moved” text; exit code `1`.
- **Dependencies**: Python 3, `sys`.
- **Integration role**: Prevents stale source-tree execution; points to `$builddir/run`.
- **Risks**: Breakage in scripts expecting direct execution from repository checkout.
- **Study notes**: Actual command implementation is external to this file.

### `sources/virtualization-containers/qemu/scripts/qmp/qom-list`
- **Purpose**: Redirect/failure shim for `qom-list`.
- **Important symbols/config**: stderr relocation message; `sys.exit(1)`.
- **Dependencies**: Python 3, `sys`.
- **Integration role**: Encourages consistent invocation through configured build environment.
- **Risks**: Legacy tooling gets non-zero exit; must adapt command path.
- **Study notes**: No domain logic here; only migration signaling.

### `sources/virtualization-containers/qemu/scripts/qmp/qom-set`
- **Purpose**: Redirect stub for `qom-set`.
- **Important symbols/config**: stderr instruction to use `$builddir/run qom-set [...]`; exit `1`.
- **Dependencies**: Python 3, `sys`.
- **Integration role**: Source-tree placeholder preserving command discoverability while forcing migration.
- **Risks**: Hard failure for old paths can disrupt automated configuration routines.
- **Study notes**: Inspect build-generated runner for real QOM property-set behavior.

### `sources/virtualization-containers/qemu/scripts/qmp/qom-tree`
- **Purpose**: Redirect stub for `qom-tree`.
- **Important symbols/config**: stderr move notice; `sys.exit(1)` fail-fast.
- **Dependencies**: Python 3, `sys`.
- **Integration role**: Uniform relocation pattern across QMP/QOM helper scripts.
- **Risks**: Direct repo execution fails; user confusion possible if stderr not surfaced.
- **Study notes**: Consistent with other wrappers: this file is intentionally non-functional.

