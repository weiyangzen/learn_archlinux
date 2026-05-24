# Research: sources/base-system/sudo/plugins/sudoers/regress/corpus/seed/policy/policy.1

Source group: `group-008367-b605ddf33160`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/regress/corpus/seed/policy/policy.1`
- **Purpose:** Empty seed input for the sudoers policy corpus; exercises parser behavior on zero-length content.
- **Important symbols/config:** None present.
- **Dependencies:** Policy corpus reader/parser must tolerate missing keys and EOF-only input.
- **Integration role:** Edge-case seed in regression/fuzz-style coverage to ensure safe defaults or clean failure.
- **Risks:** Null/empty-input parsing bugs, unexpected implicit defaults, or crash on absent required fields.
- **Study notes:** Use as a baseline when comparing required-field enforcement against `policy.2+`.

## `sources/base-system/sudo/plugins/sudoers/regress/corpus/seed/policy/policy.2`
- **Purpose:** Minimal valid-looking test case (`user/uid/gid/host`) for basic policy parsing.
- **Important symbols/config:** `user=root`, `uid=0`, `gid=0`, `host=localhost`.
- **Dependencies:** Key-value parser and any policy logic that maps username + numeric IDs.
- **Integration role:** Lightweight “smoke” seed to verify core identity/host fields are accepted.
- **Risks:** Identity mismatch handling (name vs numeric IDs), assumptions around omitted fields.
- **Study notes:** Good reference for minimum field set expected by this corpus format.

## `sources/base-system/sudo/plugins/sudoers/regress/corpus/seed/policy/policy.3`
- **Purpose:** Security regression seed explicitly labeled to reproduce **CVE-2021-3156** conditions.
- **Important symbols/config:** `run_shell=true`, `sudoedit=true`, `argv=foo`, `argv=\`, and a very large `argv=AAAA...` payload.
- **Dependencies:** Argument parsing/unescaping path for sudoedit/shell mode in sudoers policy plugin.
- **Integration role:** Negative test to ensure malformed/hostile argv input is handled safely.
- **Risks:** Memory-safety regressions (overflow/corruption), parser state bugs with trailing backslash, oversized-input handling.
- **Study notes:** Track how repeated `argv` lines are accumulated and bounds-checked; compare secure behavior to historical vulnerable path.

## `sources/base-system/sudo/plugins/sudoers/regress/corpus/seed/policy/policy.4`
- **Purpose:** Rich, realistic invocation seed for `sudo -u nobody /usr/bin/id`.
- **Important symbols/config:** Plugin metadata (`plugin_path`, `plugin_dir`), run-as target (`runas_user=nobody`), identity/session fields, groups, tty/host/network, many `rlimit_*`, and `argv=/usr/bin/id`.
- **Dependencies:** Full policy input parser, sudoers plugin loading conventions, rlimit and credential field handling.
- **Integration role:** Broad integration seed covering environment/process/resource metadata ingestion before policy decision.
- **Risks:** Platform/path assumptions (`/usr/libexec/...`), parsing of `infinity` and numeric tuples, subtle type/format handling bugs.
- **Study notes:** Useful schema exemplar for supported keys and value formats in policy corpus entries.

## `sources/base-system/sudo/plugins/sudoers/regress/corpus/seed/policy/policy.5`
- **Purpose:** Rich sudoedit-mode seed for `sudoedit /etc/hosts`.
- **Important symbols/config:** `progname=sudoedit`; two argv entries (`sudoedit`, `/etc/hosts`) plus full identity/session/rlimit context.
- **Dependencies:** Same parser surface as `policy.4`, plus sudoedit-specific decision path.
- **Integration role:** Complements command-exec case with edit-mode behavior and argv interpretation differences.
- **Risks:** Sudoedit argv normalization/parsing regressions, path-handling edge cases in edit mode.
- **Study notes:** Compare directly with `policy.3` to validate hardened handling of sudoedit-related argument patterns.

