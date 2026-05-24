# Research: sources/base-system/systemd/test/fuzz/fuzz-execute-serialize/oss-fuzz-429112745

Source group: `group-008916-f30906414b66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/test/fuzz/fuzz-execute-serialize/crash-395e`
- **Purpose**: Minimal crash reproducer seed targeting `exec-parameters-n-storage-fds`.
- **Important symbols/config**: `exec-parameters-n-storage-fds=1782` (large-ish FD count input).
- **Dependencies**: Consumed by the `fuzz-execute-serialize` parser/deserializer path for `ExecParameters`.
- **Integration role**: Regression corpus entry to ensure prior crash condition stays fixed.
- **Risks**: Count/value mismatches (e.g., `n-storage-fds` vs actual FD arrays) can trigger bounds, allocation, or logic errors.
- **Study notes**: Pair this with seeds that include `exec-parameters-fds` to test count consistency handling.

## `sources/base-system/systemd/test/fuzz/fuzz-execute-serialize/crash-622a`
- **Purpose**: Crash seed for malformed root hash parsing and tokenizer robustness.
- **Important symbols/config**: Repeated `exec-context-root-hash=...`, mixed case hex, corrupted bytes, typo-like key fragments (`exeec-unx-euucmask`).
- **Dependencies**: `ExecContext` field parsing, string/hex validation, line splitting.
- **Integration role**: Exercises error recovery when lines are partially valid and partially corrupted.
- **Risks**: Invalid UTF-8/control bytes, duplicate keys, and near-key collisions can expose parser state bugs.
- **Study notes**: Useful for checking whether parser rejects/ignores malformed keys without corrupting subsequent valid entries.

## `sources/base-system/systemd/test/fuzz/fuzz-execute-serialize/initial`
- **Purpose**: Baseline “all-known-keys” seed with empty values.
- **Important symbols/config**: Broad coverage across `exec-context-*`, `exec-command-*`, `exec-parameters-*`, `exec-runtime-*`, `exec-cgroup-context-*`.
- **Dependencies**: Serializer/deserializer key registry and default-value handling across multiple structs.
- **Integration role**: Canonical starting corpus entry; ensures every recognized key path is reachable.
- **Risks**: Empty-value semantics differ by type (bool/int/path/list), so default coercion bugs are likely here.
- **Study notes**: Best reference for supported key namespace and expected key spelling/prefix grouping.

## `sources/base-system/systemd/test/fuzz/fuzz-execute-serialize/mount-images`
- **Purpose**: Focused seed for `exec-context-mount-image` syntax variants.
- **Important symbols/config**:
  - `/dev/foo / root:suid`
  - image with one partition option (`root:noatime`)
  - image with multiple option groups (`root:noatime home:relatime`)
- **Dependencies**: Mount-image option parser, path parsing, option list splitting.
- **Integration role**: Valid-ish structured inputs for mount-image configuration handling.
- **Risks**: Ambiguous tokenization, option namespace parsing, repeated mount targets.
- **Study notes**: Good for differential testing against malformed mount-image lines (as seen in fuzz crash seeds).

## `sources/base-system/systemd/test/fuzz/fuzz-execute-serialize/oss-fuzz-429112745`
- **Purpose**: OSS-Fuzz-derived crashing/minimized corpus entry (issue id in filename).
- **Important symbols/config**: Heavy key corruption, truncated lines, NUL bytes, mixed valid fragments (`keyring-mode=private`, `tty-rows=4294967295`, `device-policy=auto`).
- **Dependencies**: Robust line reader, key matcher, numeric parser, UTF-8/binary-safe handling.
- **Integration role**: Real-world adversarial fuzz sample preserving parser stress patterns from OSS-Fuzz.
- **Risks**: Parser desynchronization, integer edge handling, silent misparse of near-valid keys.
- **Study notes**: High-value seed for sanitizer runs (ASan/UBSan) and recovery-path coverage.

## `sources/base-system/systemd/test/fuzz/fuzz-execute-serialize/state`
- **Purpose**: Rich, coherent serialized state sample representing a plausible runtime/service execution config.
- **Important symbols/config**:
  - `exec-context-*`: practical values (`umask=0022`, stdio modes, syscall errno, mount image).
  - `exec-command-*`: `mount`.
  - `exec-parameters-*`: runtime scope, env, cgroup metadata, fd fields, unit/invocation IDs.
  - `exec-cgroup-context-*`: accounting toggles, task limits, OOM/memory-pressure settings.
- **Dependencies**: Cross-struct deserialization and type parsing for enums, limits, IDs, paths, bools.
- **Integration role**: “Near-real” corpus anchor that complements purely malformed seeds.
- **Risks**: Boundary values (`tty-rows/columns=4294967295`, `syscall-errno=2147483646`) may expose signed/unsigned and range bugs.
- **Study notes**: Compare against `initial` to map defaults vs explicitly serialized fields; compare against crash seeds to identify where malformed input diverges from valid grammar.

