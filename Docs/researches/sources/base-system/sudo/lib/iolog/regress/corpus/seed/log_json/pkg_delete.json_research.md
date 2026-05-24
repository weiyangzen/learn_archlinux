# Research: sources/base-system/sudo/lib/iolog/regress/corpus/seed/log_json/pkg_delete.json

Source group: `group-008257-588387f5aaba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `id.json`
- **Purpose:** High-fidelity seed for sudo I/O log JSON parsing/regression using a simple `id` command.
- **Important symbols/config:** Full metadata shape is present: `timestamp.{seconds,nanoseconds}`, terminal size (`columns`, `lines`), execution identity (`runuid=0`, `rungid=0`, `runuser=root`, `rungroup=wheel`), cwd fields (`runcwd`, `submitcwd`), and sudo provenance (`SUDO_*` env keys).
- **Dependencies:** Consumed by test/fuzz corpus readers expecting sudo log-event JSON with mixed scalar, array, and nested-object fields.
- **Integration role:** Acts as a “rich schema” sample that includes fields missing in other seeds (notably `rungid`, `runcwd`, `rungroup`).
- **Risks:** Hardcoded host/user/path values may cause brittle assertions if tests compare exact strings instead of structure.
- **Study notes:** Use as baseline when checking optional-vs-required field behavior in the JSON decoder.

### `ls.json`
- **Purpose:** Seed for a lightweight sudo command event (`/bin/ls`) with compact `runargv`.
- **Important symbols/config:** Includes common sudo env (`SUDO_COMMAND`, `SUDO_USER`, `SUDO_UID`, `SUDO_GID`) and terminal context (`TERM=tmux`, `ttyname`), but omits some identity/cwd fields found in `id.json`.
- **Dependencies:** Same JSON event parser path; specifically useful for optional-field handling.
- **Integration role:** “Partial schema” counterpart to richer seeds, validating tolerant decoding.
- **Risks:** If schema validation becomes strict, this fixture can fail due to omitted keys like `rungid`/`runcwd`.
- **Study notes:** Compare field presence matrix against `id.json` to map intended optionality.

### `mailq.json`
- **Purpose:** Seed for another single-command sudo event (`/usr/bin/mailq`) with typical root escalation context.
- **Important symbols/config:** Similar structure to `ls.json`; includes `submitcwd=/home/millert`, `TERM=tmux`, and `SUDO_COMMAND=/usr/bin/mailq`.
- **Dependencies:** Exercises same parser path with different command identity and cwd provenance.
- **Integration role:** Adds command diversity while keeping schema mostly minimal.
- **Risks:** Near-duplicate structure may reduce marginal coverage unless tests assert command-specific values.
- **Study notes:** Useful for verifying command path normalization and env-array order stability.

### `make.json`
- **Purpose:** Seed for multi-argument command capture (`make -C ... install`) under sudo.
- **Important symbols/config:** `runargv` is multi-element; `SUDO_COMMAND` is reconstructed as a space-joined string; cwd and target build path differ (`submitcwd` vs `runargv` `-C` argument).
- **Dependencies:** Parser plus any logic that correlates `command`, `runargv`, and `SUDO_COMMAND`.
- **Integration role:** Covers argument-rich invocation, not just single-token command runs.
- **Risks:** Quoting/escaping regressions can appear if command-string reconstruction diverges from argv tokenization.
- **Study notes:** Good fixture for tests around argv fidelity and audit-log string rendering.

### `pkg_add.json`
- **Purpose:** Seed for package installation command under sudo (`pkg_add p5-PDF-API2`).
- **Important symbols/config:** Multi-token `runargv`, matching `SUDO_COMMAND`, root run context, and long inherited `PATH`.
- **Dependencies:** Same JSON reader; can also validate handling of package-like argument tokens containing punctuation.
- **Integration role:** Represents administrative package-management activity in corpus variety.
- **Risks:** Token parsing bugs may mishandle package names with dashes/numbers if split logic is incorrect.
- **Study notes:** Pair with `pkg_delete.json` to verify consistent handling across related admin commands.

### `pkg_delete.json`
- **Purpose:** Seed for package removal command (`pkg_delete chordpro`) as complementary admin action.
- **Important symbols/config:** Mirrors `pkg_add` structure; same sudo provenance style and terminal metadata.
- **Dependencies:** Shared parser/regression harness for log JSON events.
- **Integration role:** Adds inverse operation to improve behavioral breadth without changing schema complexity.
- **Risks:** Similarity with `pkg_add` can hide edge cases unless tests differentiate by command semantics.
- **Study notes:** Check whether tests treat these as distinct behavioral scenarios or only generic parse cases.

### `printenv.json`
- **Purpose:** Seed focused on environment visibility/sanitization (`/usr/bin/printenv`) under sudo.
- **Important symbols/config:** Notable env profile: `PATH=/tmp`, `SUDO_USER=testdude`, `SUDO_UID/GID=1000`; `runargv` stores absolute executable path, and includes `runcwd`/`submitcwd`.
- **Dependencies:** Parser plus any logic validating sudo env propagation and secure-path behavior in logs.
- **Integration role:** Security-relevant fixture for env-content correctness rather than command complexity.
- **Risks:** Env ordering/content assumptions can break if tests are overly strict; path sanitization expectations may vary by policy/config.
- **Study notes:** Use this file when auditing how log JSON captures potentially policy-modified environment variables.

