# Research: sources/base-system/systemd/src/ask-password/io.systemd.ask-password.policy

Source group: `group-008577-795299aace64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/ask-password/ask-password.c`

**Purpose**
Implements `systemd-ask-password` as both:
1. a CLI tool that asks via TTY/agent and prints password(s), and  
2. a Varlink service (`io.systemd.AskPassword.Ask`) for programmatic password queries.

**Important symbols/configuration**
- Global runtime args/state: `arg_*` variables (`arg_flags`, `arg_timeout`, `arg_message`, `arg_varlink`, etc.).
- `parse_argv()`:
  - Parses CLI options (`--echo`, `--emoji`, `--timeout`, `--id`, `--keyname`, `--credential`, `--multiple`, etc.).
  - Notable behavior: `--echo` long form accepts optional arg; `-e` implies echo on.
  - `--emoji=auto` hides emoji when echo is enabled.
  - Detects Varlink invocation via `sd_varlink_invocation(SD_VARLINK_ALLOW_ACCEPT)`.
- Varlink path:
  - `MethodAskParameters` + JSON dispatch table define accepted request fields.
  - `vl_method_ask()` enforces polkit with action `"io.systemd.ask-password.ask"`.
  - Converts timeout fields into `AskPasswordRequest.until`; zero timeout means cache-only (`ASK_PASSWORD_NO_AGENT`).
  - Maps selected errors to Varlink errors (`NoPasswordAvailable`, `TimeoutReached`).
- CLI path:
  - `run()` sets default `ASK_PASSWORD_USER` when unprivileged.
  - Calls `ask_password_auto()` and prints one or many results depending on `--multiple`.

**Dependencies**
- Internal systemd components: `ask-password-api.h`, `bus-polkit.h`, `varlink-util.h`, `json-util.h`, `parse-argument.h`, `time-util.h`, etc.
- Generated Varlink interface header: `varlink-io.systemd.AskPassword.h`.
- Polkit integration via `varlink_verify_polkit_async_full()`.

**Integration role**
- Frontend entrypoint for secret prompting used by other systemd flows (interactive and agent-based).
- Exposes a controlled IPC API through Varlink with policy gating and structured JSON responses.

**Risks / edge cases**
- `arg_flags` is global mutable state and is modified inside `vl_method_ask()` per request; per-call overrides can persist into later requests in the same server process.
- Timeout semantics combine relative (`timeoutUSec`) and absolute (`untilUSec`) by `MIN(...)`; callers must use compatible clock/time interpretation.
- `--no-output` still collects secrets in memory (`l`) before suppressing print; memory is erased on cleanup, but handling remains sensitive.

**Study notes**
- Track `AskPasswordFlags` transitions through CLI parse and Varlink overrides; this is the core behavior control.
- Follow `ask_password_auto()` contract to understand agent/TTY/cache selection and exact error meanings.
- Verify whether Varlink server is expected single-shot or multi-request to assess global-state leakage impact.

---

## `sources/base-system/systemd/src/ask-password/io.systemd.ask-password.policy`

**Purpose**
Defines polkit authorization for action `io.systemd.ask-password.ask` (interactive password query permission).

**Important symbols/configuration**
- Action ID: `io.systemd.ask-password.ask` (must match C code authorization check string).
- Defaults:
  - `allow_active`: `yes`
  - `allow_any`: `auth_admin_keep`
  - `allow_inactive`: `auth_admin_keep`

**Dependencies**
- Consumed by polkit runtime.
- Installed by this module’s `meson.build`.

**Integration role**
- Security boundary for Varlink method access in `vl_method_ask()`.

**Risks / edge cases**
- Active sessions are allowed without admin auth by default; this is convenient but could be abused by untrusted local apps to trigger password prompts.
- Any mismatch between this action ID and code would break expected authorization behavior.

**Study notes**
- Keep this file and `varlink_verify_polkit_async_full(..., "io.systemd.ask-password.ask", ...)` in lockstep.
- Review distro/site overrides since effective policy may differ from upstream default.

---

## `sources/base-system/systemd/src/ask-password/meson.build`

**Purpose**
Build/install wiring for the ask-password component.

**Important symbols/configuration**
- Adds public executable `systemd-ask-password` from `ask-password.c`.
- Installs `io.systemd.ask-password.policy` to `polkitpolicydir`.

**Dependencies**
- Relies on higher-level meson templates/settings (`executable_template`, `polkitpolicydir`).
- Implicitly depends on linkable systemd libs used by `ask-password.c`.

**Integration role**
- Ensures both binary and policy are shipped together so Varlink+polkit path works at runtime.

**Risks / edge cases**
- If policy installation is skipped/misconfigured, authorization behavior for Varlink calls may fail or degrade.
- Build visibility as `'public': true` means this tool is part of exposed installed binaries; compatibility expectations are higher.

**Study notes**
- Confirm packaging includes both executable and policy artifact.
- Cross-check target install dir for polkit on downstream builds.

