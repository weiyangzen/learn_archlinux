# Research: sources/security/gnutls/tests/dtls/dtls-resume.sh

Source group: `group-026721-3b831c49a624`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/tests/dtls/dtls-nb`
**Purpose**
- Smoke/regression script for DTLS handshake robustness in **nonblocking** mode (`-nb`), focused on packet reordering and repeated packet drops.

**Important symbols/configuration**
- `set -e`: fail fast on first failing command.
- `WINDIR` guard: exits `77` (skip) on Windows-like environments.
- Invokes `./dtls-stress` with:
  - `-nb` for nonblocking I/O.
  - explicit permutations: `-shello`, `-sfinished`, `-cfinished`.
  - optional dropped packet names (each target packet is dropped 3 times by `dtls-stress` logic).
  - two `-full` mutual-auth cases.

**Dependencies**
- External binary: `dtls-stress`.
- Relies on shell test harness semantics where exit code `77` means skipped.

**Integration role**
- Narrow, deterministic scenario set complementing broader DTLS stress coverage; specifically validates nonblocking handshake state machine behavior under reordering/loss.

**Risks**
- Coverage is curated, not exhaustive.
- Test intent is encoded in terse permutations/packet lists; easy to misread or break when handshake flight composition changes upstream.

**Study notes**
- Map each invocation to `run_one_test()` behavior in `dtls-stress.c` to understand exactly which filters/permutations are active.


### FILE: `sources/security/gnutls/tests/dtls/dtls-resume.sh`
**Purpose**
- Regression script for **session resumption DTLS** behavior under packet permutation/loss, including reordered ChangeCipherSpec/Finished paths.

**Important symbols/configuration**
- `set -e`, `WINDIR` skip (`77`), then repeated `./dtls-stress -resume ... -d`.
- Uses resumed-mode permutation domains:
  - `-sfinished` as 3-packet flight in resume mode.
  - `-cfinished` as 2-packet flight in resume mode.
- Includes packet-drop scenarios for `SHello`, `CChangeCipherSpec`, `SChangeCipherSpec`, `CFinished`, `SFinished`.

**Dependencies**
- `dtls-stress` resume path and its in-memory session DB callbacks (`db_store/db_fetch`).

**Integration role**
- Targets a high-risk handshake variant (resumption) separately from full/non-resumed scripts, likely because full exhaustive resumed runs are intentionally not implemented.

**Risks**
- Uses fixed scenarios only; no batch/full combinatorial run here.
- `-d` enables debug output, which can be noisy and harder to parse in CI logs.

**Study notes**
- Cross-check with `dtls-stress.c` guard: resumed mode cannot combine with `-full`, and “full run” for resumed mode exits with code `5`.


### FILE: `sources/security/gnutls/tests/dtls/dtls-stress.c`
**Purpose**
- Core DTLS stress test engine that programmatically perturbs handshake traffic:
  - packet **permutation** of handshake flights,
  - packet **drop** filters (drop first 3 matches),
  - optional crude **replay** behavior,
  - optional nonblocking execution,
  - optional resumed/full handshake modes.

**Important symbols/configuration**
- Compile-time gate: only active when POSIX timers are available; otherwise `main()` exits `77`.
- Global mode flags: `nonblock`, `replay`, `full`, `resume`, `timeout_seconds`, `retransmit_milliseconds`, `run_to_end`, `job_limit`.
- Permutation tables:
  - `permutations2`, `permutations3`, `permutations5` with corresponding string names.
- Filter architecture:
  - `filter_chain[]` + `filter_run_next()` pipeline.
  - `DECLARE_FILTER(...)`: per-packet drop filters (3 drops each).
  - `DECLARE_PERMUTE(...)`: flight capture/reorder/release filters.
- Handshake message matching:
  - low-level checks on DTLS record bytes (`buffer[0]`, `buffer[13]`, etc.).
- Deadlock protection:
  - `killtimer_set()` arms process-kill timeout at `2 * timeout_seconds`.
- Client/server execution:
  - `socketpair(AF_LOCAL, SOCK_STREAM)` transport for deterministic local stressing.
  - forked server/client children; parent observes client result and terminates server.
- Resume support:
  - in-memory `saved_data` via `gnutls_db_set_*` callbacks.
- Run modes:
  - single test (`-shello/-sfinished/-cfinished` or packet names),
  - batch IDs from stdin (`-batch`),
  - exhaustive combinatorial runs (`run_all_tests`) except resumed full-run.
- Exit semantics (documented and implemented): `0` pass, `1` test failures, `4` master errors, `8` CLI parse errors; plus other explicit exits (`5` unsupported mode).

**Dependencies**
- GnuTLS APIs: session/credentials/DTLS timeout/log/audit/database callbacks.
- POSIX: `fork`, `waitpid`, `poll`, `timer_create`, signals, sockets, `fcntl`.
- Local test assets: `cert-common.h`, `../utils.h`, `config.h`.

**Integration role**
- Backbone executable used by shell wrappers (`dtls.sh`, `dtls-nb`, `dtls-resume.sh`) and likely wider test harnesses; provides reproducible IDs and machine-readable status lines for triage/replay.

**Risks**
- Message classification uses hard-coded byte offsets/types; protocol framing changes could silently invalidate filter matching.
- Global mutable state (`saved_data`, filter states, `run_id`) would be unsafe in threads; current process-per-test design avoids most contention.
- Replay mode is intentionally “very crude”; may generate unrealistic traffic artifacts.
- Potential memory lifecycle edge cases if abnormal exits bypass cleanup (acceptable for short-lived test processes, but still relevant).

**Study notes**
- Best entry points: `main()` option parse → `run_one_test()` → filter setup → `run_test()` → `client()/server()`.
- For debugging a failing script case, reconstruct ID encoding/decoding via `run_id` formula and `run_test_by_id()`.


### FILE: `sources/security/gnutls/tests/dtls/dtls.sh`
**Purpose**
- Main DTLS stress regression script for normal blocking mode, mixing full-handshake and non-full scenarios with packet permutation/drop/replay stressors.

**Important symbols/configuration**
- `set -e`, `WINDIR` skip (`77`).
- Invocations include:
  - `-full` mutual-cert cases,
  - one `-r` replay scenario,
  - several targeted permutation + drop combinations matching known fragile handshake points.

**Dependencies**
- `dtls-stress` binary and its full/non-full filter/permutation logic.

**Integration role**
- High-level curated scenario runner; likely the primary deterministic DTLS stress script, with `dtls-nb` and `dtls-resume.sh` covering specialized variants.

**Risks**
- Scenario list is static and hand-picked; regressions outside these combinations can escape.
- Duplicate-looking patterns across scripts can drift if one script is updated without the others.

**Study notes**
- Compare this file against `dtls-nb` to isolate effects of nonblocking mode only.
- Use `dtls-stress -batch` and emitted test IDs for focused reproduction when extending coverage.

