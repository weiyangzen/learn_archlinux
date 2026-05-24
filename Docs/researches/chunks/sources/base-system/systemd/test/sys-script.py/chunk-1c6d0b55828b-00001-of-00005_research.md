### `sources/base-system/systemd/test/sys-script.py` (chunk `1c6d0b55828b-00001-of-00005`)

**Purpose**
- Builds a synthetic `sys/` tree inside a caller-provided target directory for tests.
- Emulates many Linux sysfs/debugfs nodes with realistic permissions and payloads, especially `/sys/kernel/slab/*`, `/sys/kernel/debug/*`, `/sys/kernel/uids/*`, `/sys/power/*`, and `/sys/firmware/memmap/*`.

**Important symbols/configuration**
- `d(path, mode)`: mkdir helper with explicit mode.
- `l(path, src)`: symlink helper (defined here; not used in this chunk).
- `f(path, mode, contents)`: write binary contents then chmod.
- CLI contract:
- Requires one arg `<target dir>`.
- Exits if target dir missing.
- `chdir` into target, deletes pre-existing `sys/` via `shutil.rmtree`, then recreates fixture from scratch.
- Uses octal modes (`0o775`, `0o664`, etc.) to mimic kernel pseudo-file permissions.
- Stores many multi-line `alloc_calls`/`free_calls` blobs under slab caches to simulate allocator trace data.
- Chunk ends mid-write (`sys/firmware/...`), so file construction continues in later chunks.

**Dependencies**
- Standard library only: `os`, `shutil`, `sys`.
- No external modules, no runtime kernel/sysfs dependency (data is fully synthetic).

**Integration role**
- Acts as deterministic test data generator for systemd tests that parse/interact with sysfs-like structures.
- Provides broad coverage across memory caches, block/network/filesystem/kernel debug nodes, likely for robustness of parsers and status collectors under realistic-but-static input.

**Risks**
- Very large hardcoded fixture is brittle and hard to review.
- Data likely kernel-version-specific; parser tests may overfit to this snapshot.
- Destructive behavior (`rmtree('sys')`) is safe only within controlled test targets.
- Permission/format assumptions may differ on non-Linux filesystems or unusual umask behavior.

**Study notes**
- Treat this as a fixture compiler, not business logic.
- For understanding consumers, map which tests read which subtree (`slab`, `debug/bdi`, `uids`, `memmap`) to identify minimal required fixture shape.
- Later chunks are needed to confirm full tree completion and whether `l()` gets used.
