# Research: sources/base-system/zstd/tests/cli-tests/common/permissions.sh

Source group: `group-009613-0a7371f47bbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/tests/cli-tests/common/format.sh`
- **Purpose:** Provides small helpers for format-related CLI tests: feature detection (`--format=<x>` support) and expected file extension mapping.
- **Important symbols/configuration:**  
  - `zstd_supports_format()`: runs `zstd -h` and greps for `--format=$1`, redirecting noise to `$INTOVOID`.  
  - `format_extension()`: normalizes format names to extensions (`zstd -> zst`, `gzip -> gz`, fallback to raw input).
- **Dependencies:** Sources `"$COMMON/platform.sh"` for `$INTOVOID`; depends on `zstd`, `grep`, `printf`.
- **Integration role:** Shared utility for test scripts that branch on supported formats and verify output naming conventions.
- **Risks:**  
  - Help-text parsing is brittle if `zstd -h` output changes.  
  - `printf "$1"` uses format string directly; unusual `%` in input could misbehave (likely controlled test input, but still a shell sharp edge).
- **Study notes:** Good example of keeping cross-test logic centralized; detection is capability-based, not version-based.

### `sources/base-system/zstd/tests/cli-tests/common/mtime.sh`
- **Purpose:** Cross-platform file mtime assertion helper for CLI tests.
- **Important symbols/configuration:**  
  - `MTIME`: command template selected by OS (`stat -c %Y` on Linux-like; `stat -f %m` on BSD/macOS).  
  - `assertSameMTime()`: compares two file mtimes and calls `die` on mismatch.
- **Dependencies:** Sources `platform.sh` for `$UNAME` and likely shared `die` definition from broader test harness; depends on `stat`.
- **Integration role:** Used by tests validating timestamp preservation/propagation (e.g., compress/decompress metadata behavior).
- **Risks:**  
  - Assumes `stat` syntax by OS family only; edge environments may differ.  
  - Second-level resolution may hide sub-second differences.
- **Study notes:** Pattern mirrors other metadata helpers (permissions), reinforcing portable test assertions via command indirection.

### `sources/base-system/zstd/tests/cli-tests/common/permissions.sh`
- **Purpose:** Cross-platform helpers to assert file mode bits in tests.
- **Important symbols/configuration:**  
  - `GET_PERMS`: OS-specific `stat` mode extraction (`-c %a` vs `-f %Lp`).  
  - `assertFilePermissions(file, expected_mode)` and `assertSamePermissions(file1, file2)`.
- **Dependencies:** Sources `platform.sh` for `$UNAME`; relies on `stat` and `die`.
- **Integration role:** Shared metadata verification primitive for tests checking permission preservation or expected mode outputs.
- **Risks:**  
  - Numeric mode comparison only; does not capture ACLs/xattrs.  
  - Platform-specific `stat` portability still depends on accurate OS detection.
- **Study notes:** Simple abstraction avoids duplicating fragile `stat` syntax across many test cases.

### `sources/base-system/zstd/tests/cli-tests/common/platform.sh`
- **Purpose:** Central platform-detection and environment-normalization layer for CLI tests.
- **Important symbols/configuration:**  
  - `UNAME=$(uname)`; `isWindows`, `INTOVOID`, `DEVDEVICE` selected from `UNAME`/`OS`.  
  - `MD5SUM` command mapping by platform (`md5sum`, `md5 -r/-n`, etc.).  
  - `md5hash()`: reads first 32 chars of hash output via `dd`, then newline.  
  - `DIFF` override (`gdiff` on SunOS).  
  - `hasMT`: probes whether zstd multi-threading is available by parsing `zstd -v -T2` stderr.  
  - `NON_DETERMINISTIC`: set if `zstd -vv --version` mentions non-deterministic.
- **Dependencies:** `uname`, shell env var `OS`, `zstd`, `grep`, `dd`, hash tools, `diff/gdiff`.
- **Integration role:** Foundational include for common test behavior; other helpers (`format.sh`, `mtime.sh`, `permissions.sh`) consume its globals.
- **Risks:**  
  - Heavy reliance on output-text probing (`grep` on human-readable messages).  
  - Global mutable variables can be overridden by sourcing order/caller environment.  
  - Windows detection via `OS=Windows*` is environment-convention dependent.
- **Study notes:** This file is the portability spine of the CLI test suite; understanding these globals is key before interpreting any test conditionals.

