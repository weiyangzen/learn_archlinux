# Research: sources/security/libcap/progs/mkcapshdoc.sh

Source group: `group-026772-21b020f08f19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/libcap/progs/.gitignore`
- **Purpose**: Keeps built binaries/test artifacts in `progs/` out of version control.
- **Important entries**: `capsh`, `tcapsh-static`, `getcap`, `getpcaps`, `setcap`, `verify-caps`, `compare-cap`, `uns_test`.
- **Dependencies/config**: Mirrors outputs from `Makefile` targets and test helpers (`quicktest.sh` expects some of these).
- **Integration role**: Prevents noisy diffs during local builds and privileged test runs.
- **Risks**: List can drift from actual build outputs (stale tracked files or unignored new artifacts).
- **Study notes**: Compare against `Makefile clean` and test script temp files when auditing artifact hygiene.

### `sources/security/libcap/progs/Makefile`
- **Purpose**: Builds/install/tests libcap user-space programs (`getcap`, `getpcaps`, `setcap`, `capsh`) with dynamic/static variants.
- **Important symbols/configuration**:
  - `PROGS=getpcaps getcap setcap`; `all: $(BUILD) capsh`.
  - Build mode switches: `DYNAMIC`, `LIBCSTATIC`, `LDFLAGS`, `LDFLAGS_SUFFIX`, `DEPS`.
  - `capshdoc.c.cf` generation/verification via `mkcapshdoc.sh` + `diff`.
  - `sudotest` runs privileged `quicktest.sh`.
  - Optional install post-step `RAISE_SETFCAP` sets capability on installed `setcap`.
- **Dependencies**: Includes `../Make.Rules`; links against `../libcap/libcap.{so,a}` and `$(LIBCAPLIB)`.
- **Integration role**: Central glue between libcap library build, CLI tool compilation, generated docs, and privileged regression tests.
- **Risks**:
  - Static linking caveat for glibc noted in comments.
  - `sudotest` requires root-like environment and can mutate local files.
  - Generated-doc check can fail if source/doc files diverge.
- **Study notes**: Track how `CAPSH_SHELL`, `SUDO`, and install dirs come from `Make.Rules`; those control runtime behavior and packaging.

### `sources/security/libcap/progs/capsh.c`
- **Purpose**: Multi-function capability shell wrapper/test harness for manipulating Linux capabilities, securebits, IAB, UID/GID, and exec/launch flows.
- **Important symbols/configuration**:
  - Parsing helpers: `nonneg_uint`, `safe_sysconf`, `find_self`.
  - State display: `display_current`, `display_current_iab`, `display_prctl_set`, `arg_print`.
  - Capability mutation: `arg_drop`, `arg_change_amb`, `--caps`, `--inh`, `--iab`, `--mode`, `--secbits`.
  - Privilege transitions: `--uid`, `--cap-uid`, `--gid`, `--groups`, `--user`, `--chroot`, `--no-new-privs`.
  - Execution chaining: `--`, `==`, `-+`, `=+`; `do_launch()` uses `cap_launch`.
  - Doc search/explain: `--explain`, `--suggest` via `capshdoc.h`/`explanations`.
- **Dependencies**: Heavy libcap API (`cap_*`, `cap_iab_*`, `cap_mode_*`, `cap_launch_*`), Linux `prctl`, securebits, passwd/group DB, process control syscalls.
- **Integration role**: Primary diagnostic and behavioral test driver used by `quicktest.sh`; also an operator-facing debugging tool.
- **Risks**:
  - Large option parser with many stateful branches; easy to introduce regressions.
  - Security-sensitive operations (`setuid`, `setgroups`, `chroot`, ambient/bounding changes) require strict error handling.
  - Some formatting assumes <=64 capability bits in decode/explain paths.
  - Uses `strtok` over mutable buffers; safe here but brittle if reused concurrently.
- **Study notes**: Map options to libcap concepts (P/I/E/B/A + IAB + mode); `--strict` behavior is key to understanding automatic CAP_SETPCAP fixups.

### `sources/security/libcap/progs/capshdoc.c`
- **Purpose**: Compiled-in capability explanation corpus for `capsh --explain/--suggest`.
- **Important symbols/configuration**:
  - `static const char *explanationN[]` per capability index.
  - `const char **explanations[]` table.
  - `const int capsh_doc_limit = 41`.
- **Dependencies**: Included by `capsh.c` through `capshdoc.h`; generated canonically from docs by `mkcapshdoc.sh` (then checked in).
- **Integration role**: Human-facing documentation layer bound to capability IDs/names.
- **Risks**:
  - Potential drift from kernel/libcap capability set if not regenerated.
  - Text contains minor typos; mostly cosmetic but can mislead.
- **Study notes**: Treat as generated-content snapshot; verify against `../doc/values/*.txt` when updating capability taxonomy.

### `sources/security/libcap/progs/capshdoc.h`
- **Purpose**: Minimal header exporting capsh documentation tables.
- **Important symbols**: Include guard (`CAPSHDOC`), `extern const char **explanations[]`, `extern const int capsh_doc_limit`.
- **Dependencies**: Consumed by both `capsh.c` and `capshdoc.c`.
- **Integration role**: ABI boundary between generated explanation data and runtime command parser.
- **Risks**: Very low; mismatch risks only if declarations diverge from `capshdoc.c`.
- **Study notes**: `CAPSHDOC` guard is simple macro style, not path-scoped.

### `sources/security/libcap/progs/getcap.c`
- **Purpose**: CLI to display file capabilities, optionally recursive and namespace-rootid aware.
- **Important symbols/configuration**:
  - Flags: `-r` recursive, `-v` verbose, `-n` print namespace rootid, `-l` license.
  - Core callback: `do_getcap(...)` for `nftw`.
  - Uses `cap_get_file`, `cap_to_text`, `cap_get_nsowner`.
- **Dependencies**: libcap file-cap APIs; filesystem walk (`nftw`, `lstat`).
- **Integration role**: Read-side counterpart to `setcap`; also used by tests (`quicktest.sh` checks `[rootid=1]` output).
- **Risks**:
  - Non-regular files skipped unless verbose message; users may miss why no output.
  - Recursive traversal under privileged contexts may be expensive/noisy.
- **Study notes**: Namespace behavior check uses `(rootid+1 > 1)` to avoid plain rootid=0 display; review this idiom if porting.

### `sources/security/libcap/progs/getpcaps.c`
- **Purpose**: CLI to print process capabilities for given PIDs, with optional verbose/legacy formatting and IAB output.
- **Important symbols/configuration**:
  - Options: `--verbose`, `--ugly|--legacy`, `--iab`, help/license.
  - Core APIs: `cap_get_pid`, `cap_to_text`, `cap_iab_get_pid`, `cap_iab_compare`, `cap_iab_to_text`.
  - Initializes empty baseline IAB via `cap_iab_init()` to suppress trivial output unless needed.
- **Dependencies**: libcap process and IAB APIs; PID parsing with overflow/error checks.
- **Integration role**: Process introspection tool used in capability debugging and in `quicktest.sh` script checks.
- **Risks**:
  - Exits hard on missing IAB when `--iab` is requested.
  - `noiab` object lifetime is not explicitly freed (small process-lifetime leak).
- **Study notes**: Output mode differences matter for scripts; default format is `pid: caps`.

### `sources/security/libcap/progs/mkcapshdoc.sh`
- **Purpose**: Generates `capshdoc.c` from canonical documentation (`../doc/values/*.txt`) and capability name mapping.
- **Important symbols/configuration**:
  - Iterates numeric capability docs until missing file.
  - Pulls names from `../libcap/cap_names.list.h`.
  - Emits `explanations[]` table and `capsh_doc_limit`.
- **Dependencies**: `bash`, `grep`, `sed`; source docs and cap-name list.
- **Integration role**: Build-time consistency tool; `Makefile` uses it for diff-based drift detection (`capshdoc.c.cf`).
- **Risks**:
  - Assumes contiguous numbering from `0`.
  - Simple text escaping only handles quotes; unusual input could break C output.
- **Study notes**: Regenerate when adding/removing capability docs or names; review generated diff rather than hand-edit `capshdoc.c`.

### `sources/security/libcap/progs/quicktest.sh`
- **Purpose**: Privileged end-to-end regression script for capability semantics, capsh modes, ambient/bounding behavior, namespaced file caps, and kernel bug probes.
- **Important symbols/configuration**:
  - Test helpers: `try_capsh`, `pass_capsh`, `fail_capsh`.
  - Exercises `capsh`, `setcap`, `getcap`, `getpcaps`, `tcapsh-static`, optional Go `compare-cap`, and `uns_test`.
  - Covers secbits, keepcaps, uid transitions, chroot, ambient caps, IAB, namespaced rootid (`setcap -n`), script capability constraints.
- **Dependencies**: Root privileges, working binaries from `Makefile`, Linux capability support matrix, external tools (`id`, `chmod`, `chown`, etc.).
- **Integration role**: Main behavioral validation gate behind `make sudotest`.
- **Risks**:
  - Mutates local files (`privileged`, `hack.sh`, symlinks); interrupted runs can leave residue.
  - Kernel/version-dependent branches may skip tests or change expected outcomes.
  - Security-sensitive test paths intentionally attempt exploit-like behavior.
- **Study notes**: Read as executable spec for libcap expectations; failures often indicate kernel policy differences, not only userspace bugs.

### `sources/security/libcap/progs/setcap.c`
- **Purpose**: CLI to set/remove/verify file capabilities (including namespace-rootid-tagged file caps).
- **Important symbols/configuration**:
  - Options: `-r`, `-` (stdin caps), `-n <rootid>`, `-v`, `-f`, `-q`.
  - Parsing helper: `pos_uint`; stdin reader `read_caps`.
  - Core APIs: `cap_from_text`, `cap_set_nsowner`, `cap_set_file`, `cap_get_file`, `cap_compare`, `cap_get_nsowner`.
  - Proactively raises effective `CAP_SETFCAP` in caller process.
  - Linux-specific validity check: effective bits must be empty or match union of permitted+inheritable (unless `-f`).
- **Dependencies**: libcap file/process APIs; requires privilege/capability to write xattrs.
- **Integration role**: Write-side tool paired with `getcap`; heavily used by test flows and install-time capability setup.
- **Risks**:
  - Capability text mistakes are easy; tool exits hard on malformed/empty-space input.
  - `-f` can force through invalid combinations, potentially confusing users.
  - Operates only on regular non-symlink files (error paths significant for automation).
- **Study notes**: Verification mode (`-v`) is useful in CI-like checks; namespace rootid handling is central for user-namespace-safe file capabilities.

