# Research: sources/base-system/polkit/docs/man/pkttyagent.xml

Source group: `group-004331-6b924f2603e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/polkit/docs/man/meson.build`
- **Purpose**: Meson build logic to generate and install man pages from DocBook XML sources.
- **Important symbols/configuration**:
  - `xsltproc = find_program(..., required: false)` + `assert(...)`: hard fails if `xsltproc` missing.
  - `xsltproc_cmd`: shared command template using `docbook.xsl`, `--nonet`, and `man.base.url.for.relative.links` set from `pk_api_docpath`.
  - `mans`: authoritative list of generated man outputs (`polkit`, `polkitd`, `pkexec`, `pkcheck`, `pkaction`, `pkttyagent`) with section numbers.
  - `custom_target(...)` per page installs to `pk_mandir/man<sec>`.
- **Dependencies**: Meson, `xsltproc`, DocBook XSL at `http://docbook.sourceforge.net/.../docbook.xsl`, variables from parent build (`pk_api_docpath`, `pk_mandir`, `content_files`).
- **Integration role**: Connects documentation sources to packaging/install; ensures generated manpages track XML sources.
- **Risks**:
  - `--nonet` + remote stylesheet URL can break in offline/air-gapped builds unless stylesheet is cached/resolved locally.
  - Missing `xsltproc` is a hard configure-time failure.
- **Study notes**: If man generation fails, first inspect stylesheet resolution strategy and whether distro patches this to local DocBook XSL paths.

---

### FILE: `sources/base-system/polkit/docs/man/pkaction.xml`
- **Purpose**: Man page for `pkaction(1)`, describing action introspection CLI.
- **Important symbols/configuration**:
  - Main options: `--action-id <action>`, `--verbose`, `--help`, `--version`.
  - Behavior split: without `--action-id` lists all actions; with it shows one action; `--verbose` expands detail.
  - Return contract: `0` success, non-zero on failure.
- **Dependencies**: Polkit action registry (`/usr/share/polkit-1/actions/*.policy` implied by ecosystem), cross-references to `polkit(8)`, `polkitd(8)`, other CLI tools.
- **Integration role**: Operator/developer inspection tool for validating installed action metadata and policy exposure.
- **Risks**:
  - Limited error taxonomy in docs (only generic non-zero) may reduce script robustness compared with richer exit-code tools.
- **Study notes**: Use alongside `polkit(8)` “Declaring actions” when verifying action IDs and metadata correctness.

---

### FILE: `sources/base-system/polkit/docs/man/pkcheck.xml`
- **Purpose**: Man page for `pkcheck(1)`, authorization-check client for process or D-Bus subject.
- **Important symbols/configuration**:
  - Core selectors: `--action-id|-a`, subject via `--process|-p` or `--system-bus-name|-s`.
  - Auth flow flags: `--allow-user-interaction|-u`, `--enable-internal-agent`.
  - Context passing: repeatable `--detail|-d key value`.
  - Temp auth ops: `--list-temp`, `--revoke-temp`.
  - Detailed exit codes: `0` authorized, `1` not authorized, `2` no agent/no interaction, `3` dialog dismissed, `126` malformed options, `127` runtime/auth-check error.
  - Output encoding: details printed as env-style key/value with octal escaping.
- **Dependencies**: Polkit D-Bus authority, optional authentication agent availability, process identity data (PID/start-time/UID), referenced `proc(5)`.
- **Integration role**: Scriptable gatekeeper for mechanism-side checks and diagnostics without binding directly to libpolkit APIs.
- **Risks**:
  - Documented race hazards when using bare `pid` or `pid,start-time`; preferred tuple is `pid,start-time,uid`.
  - Behavior varies with agent availability and `--allow-user-interaction`, affecting non-interactive automation.
- **Study notes**: For secure callers, always pass full process tuple and treat nonzero codes distinctly (especially `2` vs `1`).

---

### FILE: `sources/base-system/polkit/docs/man/pkexec.xml`
- **Purpose**: Man page for `pkexec(1)`, privileged command launcher as another user.
- **Important symbols/configuration**:
  - Invocation model: `pkexec [--keep-cwd] [--user username] PROGRAM [ARGUMENTS...]`.
  - Agent control: `--disable-internal-agent`.
  - Security-relevant env behavior: minimal safe env, sets `PKEXEC_UID`; GUI env (`DISPLAY`, `XAUTHORITY`) only retained via action annotation `org.freedesktop.policykit.exec.allow_gui` (discouraged).
  - Action mapping annotations: `org.freedesktop.policykit.exec.path`, optional `...exec.argv1`.
  - Exit values: program’s code on success; `127` auth/error; `126` dialog dismissed.
  - Exposed variables in policy context: `program`, `command_line`, `user`, `user.gecos`, `user.display`.
- **Dependencies**: Polkit authority + auth agent, action definitions/annotations, PAM/session auth path via agent stack.
- **Integration role**: Bridge from user commands/scripts to polkit authorization policy, commonly analogous to controlled privilege escalation.
- **Risks**:
  - Argument validation is explicitly not done by `pkexec`; unsafe target programs or relaxed policy can create privilege-escalation surface.
  - Wrapper (`shebang`) usage is powerful but fragile if `argv1` annotation is misconfigured.
  - Minor doc typo: `arg choise="plain"` (likely harmless in rendered output, but indicates doc quality issue).
- **Study notes**: Review together with `polkit(8)` known annotations and rules examples to understand safe custom action design.

---

### FILE: `sources/base-system/polkit/docs/man/pkttyagent.xml`
- **Purpose**: Man page for `pkttyagent(1)`, textual authentication agent helper.
- **Important symbols/configuration**:
  - Subject targeting: `--process` or `--system-bus-name`; defaults to parent process if unspecified.
  - Registration notification: `--notify-fd <fd>` closes fd once agent registered.
  - Non-preemptive mode: `--fallback` avoids replacing existing agent.
  - Exit behavior: `127` registration failure, `126` malformed options; otherwise long-running service process.
- **Dependencies**: Polkit authority, D-Bus signal path (`...Authority::Changed`), terminal interaction.
- **Integration role**: Provides auth UX in non-GUI contexts (ssh, daemon/TTY workflows), and can be paired with `pkcheck`.
- **Risks**:
  - Same PID reuse race concerns; docs recommend `pid,pid-start-time`.
  - Long-running agent lifecycle requires explicit process management.
- **Study notes**: In automation, use `--notify-fd` for deterministic readiness rather than timing assumptions.

---

### FILE: `sources/base-system/polkit/docs/man/polkit.xml`
- **Purpose**: Core `polkit(8)` reference: architecture, action declaration, authorization rule engine, JS API, and examples.
- **Important symbols/configuration**:
  - Architecture entities: Authority (`polkitd`), authentication agents, mechanisms, subjects.
  - Policy file locations: actions in `/usr/share/polkit-1/actions/*.policy`; rules in `/etc/polkit-1/rules.d` and `/usr/share/polkit-1/rules.d`.
  - Rules ordering: lexical by basename, `/etc` wins ties over `/usr`.
  - JS API surface: `polkit.addRule`, `addAdminRule`, `log`, `spawn`; result enum includes `NO/YES/AUTH_*`.
  - Rule/runtime constraints: ECMAScript 5 compatibility expectation; script timeout behavior; helper `spawn()` timeout and execution as unprivileged `polkitd` user.
  - Subject attributes include modern hardening signal `no_new_privileges`.
  - Known annotations: `...exec.path`, `...imply`, `...owner`.
- **Dependencies**: D-Bus system bus, `polkitd`, auth agent implementations, JS engine backend (mozjs/duktape), optional helper binaries via `spawn()`.
- **Integration role**: Primary contract for mechanism developers, distro integrators, and admins defining authorization behavior.
- **Risks**:
  - Misordered `.rules` files can silently shadow intended policy.
  - `*_KEEP` results can over-authorize when decisions depend on dynamic variables.
  - `spawn()` blocks authorization processing and can degrade availability.
  - Documentation indicates engine-dependent timeout handling differences.
- **Study notes**: Treat this as authoritative for policy semantics; pair with specific mechanism docs (e.g., UDisks/systemd actions) for variable-level matching.

---

### FILE: `sources/base-system/polkit/docs/man/polkitd.xml`
- **Purpose**: Man page for `polkitd(8)`, the PolicyKit authority daemon.
- **Important symbols/configuration**:
  - Service identity: `org.freedesktop.PolicyKit1` on system bus.
  - Startup model: auto-activated by `dbus-daemon` or `systemd`; not intended for manual invocation.
  - Privilege model: starts as superuser, drops early to unprivileged `polkitd` user.
- **Dependencies**: D-Bus/systemd activation environment, `polkit(8)` policy framework.
- **Integration role**: Central decision point for all polkit authorization checks.
- **Risks**:
  - If bus activation or daemon startup is misconfigured, all dependent authorization checks fail.
  - Security posture relies on early privilege drop and correct runtime confinement.
- **Study notes**: Operational debugging should focus on bus activation, daemon logs, and rule/action validity rather than direct daemon management.

