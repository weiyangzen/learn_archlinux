# Research: sources/desktop/bubblewrap/CODE-OF-CONDUCT.md

Source group: `group-009635-452978a240c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/bubblewrap/.dir-locals.el`
- **Purpose:** Emacs local coding style for C files.
- **Important config:** `indent-tabs-mode = nil`, `c-file-style = "gnu"`.
- **Dependencies:** Emacs `dir-locals`.
- **Integration role:** Keeps contributor formatting consistent with project C style.
- **Risks:** Editor-specific; contributors not using Emacs may diverge unless other tooling enforces style.
- **Study notes:** Cross-check with `.editorconfig` to see shared style intent.

### FILE: `sources/desktop/bubblewrap/.editorconfig`
- **Purpose:** Cross-editor formatting rules for `*.[ch]`.
- **Important config:** 2-space indentation, spaces not tabs, trim trailing whitespace, GNU brace style hint.
- **Dependencies:** EditorConfig plugins/support in editors.
- **Integration role:** Baseline formatting guardrail for C headers/sources.
- **Risks:** `indent_brace_style` is not universally supported; enforcement can be uneven.
- **Study notes:** Useful when reviewing diffs for style-only churn.

### FILE: `sources/desktop/bubblewrap/.git`
- **Purpose:** Git submodule/worktree pointer.
- **Important config:** `gitdir: ../../../.git/modules/sources/desktop/bubblewrap`.
- **Dependencies:** Parent repository’s `.git/modules/...` layout.
- **Integration role:** Indicates this source is tracked as a nested Git repo.
- **Risks:** Moving/copying directory without parent `.git/modules` breaks repo metadata.
- **Study notes:** Treat this directory as a submodule checkout in automation.

### FILE: `sources/desktop/bubblewrap/CODE-OF-CONDUCT.md`
- **Purpose:** Community conduct policy reference.
- **Important symbols/configuration:** Delegates to Containers community CoC URL.
- **Dependencies:** External policy document in `containers/common`.
- **Integration role:** Governance/compliance for collaboration.
- **Risks:** External-link dependency; policy text can change upstream.
- **Study notes:** For legal/process audits, pin the referenced revision if reproducibility matters.

### FILE: `sources/desktop/bubblewrap/COPYING`
- **Purpose:** Full LGPL v2 license text.
- **Important symbols/configuration:** Defines redistribution/modification/linking terms and no-warranty clauses.
- **Dependencies:** None at runtime; legal dependency for distribution.
- **Integration role:** Primary licensing artifact for downstream packaging/compliance.
- **Risks:** Compliance mistakes around relinking/source-offer obligations.
- **Study notes:** Compare with `LICENSE` (appears duplicated content) for consistency.

### FILE: `sources/desktop/bubblewrap/LICENSE`
- **Purpose:** Also full LGPL v2 text (same substance as `COPYING`).
- **Important symbols/configuration:** Same legal clauses as above.
- **Dependencies:** None runtime.
- **Integration role:** Redundant license location for tooling/ecosystem expectations.
- **Risks:** Duplicate files can drift if edited separately.
- **Study notes:** Validate they remain byte-identical in CI/compliance checks.

### FILE: `sources/desktop/bubblewrap/NEWS.md`
- **Purpose:** Release changelog with security and feature history.
- **Important symbols/configuration:**
  - `0.11.2` (2026-04-23): CVE-2026-41163 fix; `-Dsupport_setuid` build option defaulting to disabled.
  - `0.11.1` (2026-03-21): signal/userns/pidns argument fixes.
  - `0.11.0` (2024-10-30): Meson-only build, overlay options introduced.
- **Dependencies:** Build/runtime assumptions (Meson, kernel features).
- **Integration role:** Upgrade risk assessment and behavior-change tracking.
- **Risks:** Security-sensitive operators may miss setuid-mode caveats without reading changelog.
- **Study notes:** Use with `SECURITY.md` + CLI docs when evaluating safe deployment defaults.

### FILE: `sources/desktop/bubblewrap/README.md`
- **Purpose:** High-level architecture, threat model framing, usage examples.
- **Important symbols/configuration:** Namespaces (`user`, `pid`, `ipc`, `net`, `uts`), `PR_SET_NO_NEW_PRIVS`, `--new-session`/seccomp cautions.
- **Dependencies:** Linux namespace/seccomp support; typically orchestrated by higher-level tools (Flatpak, etc.).
- **Integration role:** Explains bubblewrap as a low-level sandbox construction tool, not a policy engine.
- **Risks:** Misconfiguration risk is explicitly delegated to caller/orchestrator.
- **Study notes:** Treat “Limitations” as required reading before crafting profiles.

### FILE: `sources/desktop/bubblewrap/SECURITY.md`
- **Purpose:** Security policy and vulnerability boundary definitions.
- **Important symbols/configuration:** Distinguishes **system security** vs **sandbox security**; newer versions refuse setuid operation.
- **Dependencies:** Upstream Containers security disclosure policy.
- **Integration role:** Clarifies what is considered a bubblewrap vuln vs caller-framework vuln.
- **Risks:** Teams may over-assume bubblewrap provides complete policy isolation by itself.
- **Study notes:** Align incident triage with this boundary model.

### FILE: `sources/desktop/bubblewrap/bind-mount.c`
- **Purpose:** Implements bind/remount logic and mountinfo parsing used to enforce mount flags safely.
- **Important symbols/configuration:**
  - `bind_mount(...)`, `die_with_bind_result(...)`.
  - `parse_mountinfo(...)` builds effective mount table rooted at target.
  - `decode_mountoptions(...)` maps mountinfo options to `MS_*` flags.
  - Recursive remount applies `MS_NOSUID`, optional `MS_NODEV`, optional `MS_RDONLY`.
- **Dependencies:** Linux mount API (`mount`, `/proc/self/mountinfo`), helpers in `utils.h`.
- **Integration role:** Core primitive used by main setup path to ensure bind mounts get intended security flags.
- **Risks:** Mount table parsing/case-folding edge cases; recursive remount skips `EACCES` submounts by design.
- **Study notes:** Good file to study error taxonomy (`bind_mount_result`) and flag propagation behavior.

### FILE: `sources/desktop/bubblewrap/bind-mount.h`
- **Purpose:** Public interface for bind-mount subsystem.
- **Important symbols/configuration:** `bind_option_t`, `bind_mount_result`, `bind_mount()`, `die_with_bind_result()`.
- **Dependencies:** `utils.h` types/macros.
- **Integration role:** Contract between sandbox setup code and mount helper implementation.
- **Risks:** Bitflag layout stability matters if reused across compilation units.
- **Study notes:** Read alongside `bind-mount.c` for behavior behind each error enum.

### FILE: `sources/desktop/bubblewrap/bubblewrap.c`
- **Purpose:** Main executable logic: argument parsing, namespace/capability setup, rootfs construction, process lifecycle, and exec.
- **Important symbols/configuration:**
  - Global option state: `opt_*` flags/FDs.
  - Operation model: `SetupOp`, `SetupOpType`, linked-list queue of filesystem actions in argument order.
  - Security lifecycle: `acquire_privs()`, `drop_privs()`, `drop_cap_bounding_set()`, `set_ambient_capabilities()`, `PR_SET_NO_NEW_PRIVS`.
  - Namespace handling: `clone` flags (`CLONE_NEW*`), optional `setns`, userns UID/GID map writes.
  - PID lifecycle: `monitor_child()`, `do_init()` (PID1 reaper), `eventfd`/`signalfd` status propagation.
  - Filesystem choreography: tmpfs root, `pivot_root` twice, bind/overlay/proc/dev/tmpfs/mqueue ops via `setup_newroot()`.
  - Seccomp loading: `--seccomp` and repeatable `--add-seccomp-fd`.
- **Dependencies:** Linux-specific syscalls/features (namespaces, mounts, seccomp, capabilities, procfs), local modules (`utils.h`, `network.h`, `bind-mount.h`).
- **Integration role:** Central orchestrator that converts CLI into concrete sandbox environment.
- **Risks:**
  - High complexity and many option interactions (ordering-sensitive modifiers: `--perms`, `--size`, `--overlay-src`).
  - Kernel/version-dependent behavior and error modes.
  - Security posture is highly caller-dependent; unsafe bind/mount choices can defeat isolation.
- **Study notes:** Trace `main()` in phases: parse/validate → clone/ns setup → rootfs construction → privilege drop/seccomp → exec/monitor.

### FILE: `sources/desktop/bubblewrap/bubblewrap.jpg`
- **Purpose:** README illustration asset (“bubblewrap cat” image).
- **Important symbols/configuration:** Binary JPEG (JFIF).
- **Dependencies:** Referenced by Markdown renderer in `README.md`.
- **Integration role:** Documentation-only; no runtime effect.
- **Risks:** None to sandbox logic; possible repo size/noise concern only.
- **Study notes:** Can be ignored for code/security analysis.

### FILE: `sources/desktop/bubblewrap/bwrap.xml`
- **Purpose:** DocBook source for `bwrap(1)` man page.
- **Important symbols/configuration:**
  - Comprehensive option semantics, ordering rules, and caveats.
  - Documents JSON status output, namespace options, overlay behavior, seccomp expectations.
- **Dependencies:** DocBook toolchain for manpage generation; should stay aligned with CLI parser behavior.
- **Integration role:** Authoritative user-facing contract for command-line behavior.
- **Risks:** Drift between docs and implementation (`parse_args_recurse`, setup behavior) can mislead integrators.
- **Study notes:** Cross-check with `usage()` in `bubblewrap.c` when validating new/changed options.

