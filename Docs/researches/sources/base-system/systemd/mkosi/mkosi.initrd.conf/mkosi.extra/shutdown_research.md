# Research: sources/base-system/systemd/mkosi/mkosi.initrd.conf/mkosi.extra/shutdown

Source group: `group-008531-89dcb95772e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/mkosi/mkosi.initrd.conf/mkosi.extra/shutdown`

**Purpose**
- Wrapper script around `systemd-shutdown` used in mkosi/initrd context.
- It remaps one specific success marker exit code (`123`) to `124` so callers can confirm the *exitrd path was actually taken*.

**Important Symbols / Configuration**
- `set -eux`:
  - `-e` aborts on command failure.
  - `-u` treats unset vars as errors.
  - `-x` traces commands (useful for early-boot debugging).
- `EXIT_CODE=()`:
  - Bash array for optional extra CLI args.
- Match logic:
  - `if [[ "$*" == *"--exit-code=123"* ]]; then ... fi`
  - Detects whether the original argument string requests `--exit-code=123`.
- Rewrite behavior:
  - Appends `--exit-code=124` to final exec args when match occurs.
- Handoff:
  - `exec /usr/lib/systemd/systemd-shutdown "$@" "${EXIT_CODE[@]}"`

**Dependencies**
- Runtime requires:
  - `bash`
  - `/usr/lib/systemd/systemd-shutdown` binary from systemd.
- Assumes systemd-shutdown honors last/overriding `--exit-code` option semantics.

**Integration Role**
- Sits as a thin interception layer in mkosi’s `mkosi.extra` for initrd/exitrd flow.
- Allows higher-level tests or orchestration to distinguish:
  - generic success (`123`) vs.
  - success specifically through this wrapper/exitrd path (`124`).

**Risks / Edge Cases**
- String match uses `"$*"` glob matching; unusual quoting/concatenation patterns could affect detection.
- Depends on argument precedence in downstream `systemd-shutdown` (multiple `--exit-code` flags).
- `-x` may expose arguments in logs (usually acceptable in this boot/debug context, but notable).

**Study Notes**
- This is intentionally minimal and side-effect-free except exit-code remapping.
- Key behavior to verify in tests: passing `--exit-code=123` results in observed `124` when shutdown path runs through this script.

