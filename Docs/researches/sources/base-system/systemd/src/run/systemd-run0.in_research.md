# Research: sources/base-system/systemd/src/run/systemd-run0.in

Source group: `group-008800-ad83c6824d83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/run/empower.rules`
**Purpose**
- Polkit JavaScript rule that grants unconditional authorization for any action when the caller is in Unix group `empower`.

**Important symbols/config**
- `subject.isInGroup("empower")`
- `return polkit.Result.YES`

**Dependencies**
- Polkit rules engine (`polkit.addRule(...)`), group membership from NSS/user database.

**Integration role**
- Installed conditionally by Meson (`install_polkit`) and used by `run0 --empower` flow in `run.c`, where users may be added to/targeted with `empower` group semantics.

**Risks**
- Very broad privilege grant (“all actions”); compromise of group membership equals full polkit authorization bypass for affected actions.
- Auditing/least-privilege concerns if `empower` membership is not tightly controlled.

**Study notes**
- Verify deployment path (`polkitrulesdir`) and whether distro packaging enables `install_polkit`.
- Cross-check group lifecycle (who creates/manages `empower`, revocation process).

---

### `sources/base-system/systemd/src/run/meson.build`
**Purpose**
- Build/install wiring for `systemd-run`, `run0` symlink, PAM config generation, and optional polkit rule installation.

**Important symbols/config**
- Builds executable: `systemd-run` from `run.c`.
- `install_symlink('run0', pointing_to : 'systemd-run', install_dir : bindir)`.
- Generates PAM file from template: `systemd-run0.in` → `systemd-run0` via `jinja2_cmdline`.
- Conditional install: `if install_polkit ... empower.rules`.

**Dependencies**
- Meson build system, Jinja2 command-line templating, install dirs (`bindir`, `pamconfdir`, `polkitrulesdir`).

**Integration role**
- Enables one binary with two entry behaviors (`systemd-run` vs `run0` by invoked name).
- Connects runtime privilege path to PAM + polkit assets.

**Risks**
- Build-time option drift (`install_polkit`, `pamconfdir`) can silently change privilege behavior.
- Missing PAM file install (`pamconfdir == 'no'`) may break expected `run0` session semantics.

**Study notes**
- Confirm packaging defaults for `install_polkit` and `ENABLE_HOMED`/SELinux template variables.
- Verify generated PAM file lands where PAM stack for `run0` expects it.

---

### `sources/base-system/systemd/src/run/run.c`
**Purpose**
- Core CLI/runtime for transient unit execution:
  - `systemd-run` mode: create transient service/scope/path/socket/timer units.
  - `run0` mode: sudo-like interactive privilege escalation via transient service.

**Important symbols/config**
- Global argument state (`arg_*`) controls scope, stdio mode, transport, unit properties, timers, user/group, shell behavior, JSON output, `--empower`.
- Parsers:
  - `parse_argv()` for `systemd-run`
  - `parse_argv_sudo_mode()` for `run0`
- Privilege identity helpers:
  - `become_root()`
  - prompt/PTY styling via `shell_prompt_hue/glyph`, `pty_window_glyph`
- Unit property builders:
  - `transient_service_set_properties()`
  - `transient_scope_set_properties()`
  - `transient_timer_set_properties()`
  - `transient_cgroup_set_properties()`, `transient_kill_set_properties()`
- Execution paths:
  - `start_transient_service()`, `start_transient_scope()`, `start_transient_trigger()`
- Bus/event resiliency:
  - `RunContext`, reconnect-on-disconnect (`run_context_reconnect`, signal handlers)
- Entrypoint dispatch:
  - `invoked_as(argv, "run0")` decides mode.

**Dependencies**
- Heavy internal systemd libs/utilities (`sd-bus`, `sd-event`, JSON, unit/property helpers, PTY forwarding, policykit/password agents, NSS/user/group resolution).
- Kernel/syscalls: PTY handling, `open_tree`, uid/gid switching, `setpriority`, exec.
- D-Bus API `org.freedesktop.systemd1` (`StartTransientUnit`, unit properties, invocation ID).

**Integration role**
- Central glue between CLI semantics and systemd manager transient unit APIs.
- Implements run0 session behavior (PAM name, sudo-like env vars, prompt context, lightweight session class, optional `--empower` path).
- Coordinates UX/logging (`--wait` summaries, verbose journal follow, JSON output).

**Risks**
- `--empower` sets `AmbientCapabilities=CAP_MASK_ALL` and may add supplementary group `empower`; high privilege surface, sensitive to policy/PAM correctness.
- Complex option compatibility matrix; regressions likely around stdio/transport/scope/trigger combinations.
- Remote/local behavioral divergence (TTY, user scope, path resolution) can cause surprising failures.
- Reconnect/event logic must avoid stale state races during manager restarts.

**Study notes**
- For deep tracing, follow lifecycle: parse → `connect_bus()` → one of `start_transient_*` → property assembly.
- Map run0 security model across three files: `run.c` (`--empower` + PAMName), `systemd-run0.in` (PAM stack), `empower.rules` (polkit allow rule).
- Validate legacy compatibility branches (`ExecStartEx` fallback hint, pidfd scope fallback).

---

### `sources/base-system/systemd/src/run/systemd-run0.in`
**Purpose**
- PAM service template for `run0` sessions; rendered at build/install time.

**Important symbols/config**
- Conditional blocks:
  - `{% if ENABLE_HOMED %}` for `pam_systemd_home.so`
  - `{% if HAVE_SELINUX %}` for `pam_selinux.so`
- Session modules include `pam_loginuid`, `pam_namespace`, `pam_umask`, `pam_systemd`, `pam_unix`.
- Account phase uses `pam_unix` (and optional `pam_systemd_home` account check).

**Dependencies**
- PAM framework and installed PAM modules; Jinja2 templating variables from build config.

**Integration role**
- Activated by `run.c` setting `PAMName=systemd-run0` on transient service.
- Governs authentication/account/session behavior for run0 privilege transitions.

**Risks**
- Misconfigured PAM stack can weaken session isolation/audit or break logins/escalation flow.
- Feature-conditional modules (homed/SELinux) can create behavior differences across builds.

**Study notes**
- Compare generated output on target build to ensure expected modules are present.
- Check interaction between `pam_systemd` session handling and run0’s `XDG_SESSION_CLASS` choices from `run.c`.

