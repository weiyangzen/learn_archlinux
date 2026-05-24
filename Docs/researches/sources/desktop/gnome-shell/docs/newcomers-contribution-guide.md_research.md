# Research: sources/desktop/gnome-shell/docs/newcomers-contribution-guide.md

Source group: `group-010222-4a902e406659`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/docs/building-and-running.md`
- **Purpose**: Developer runbook for compiling and executing `gnome-shell` in multiple modes (containerized, nested, native, valgrind session).
- **Important symbols/config**: `meson setup _build`, `meson compile -C _build`, toolbox scripts (`create-toolbox.sh`, `meson-build.sh`, `run-gnome-shell.sh`), mutter refresh command `toolbox run --container gnome-shell-devel update-mutter`, runtime flags `--wayland --devkit`, `SHELL` systemd unit override for valgrind (`org.gnome.Shell@user.service` drop-in).
- **Dependencies**: Meson toolchain; mutter built from source; toolbox container runtime; dbus session tooling; systemd user services; valgrind.
- **Integration role**: Operational bridge between source tree and executable shell for local dev, regression repro, memory diagnostics.
- **Risks**: Mutter/gnome-shell lockstep drift; running outside full GNOME session disables features (e.g. logout); forgetting to revert valgrind drop-in causes slow future logins and overwritten `/tmp/gs-valgrind.txt`.
- **Study notes**: Distinguish nested (`--devkit`) vs native backend workflows; remember service override lifecycle (`edit` then `revert`).

## `sources/desktop/gnome-shell/docs/c-coding-style.md`
- **Purpose**: Canonical C style rules for gnome-shell/mutter contributors, extending GNOME defaults.
- **Important symbols/config**: Prefer C/stdint types over GLib fundamentals (exceptions: `gboolean`, `guint`/`gulong` IDs); `g_autofree`, `g_autoptr`; function/struct formatting rules; source-file section ordering; callback naming (`*_func`, `on_*`, `*_cb`); vfunc/interface naming patterns around `G_DEFINE_TYPE*`.
- **Dependencies**: GLib/GObject conventions; GNOME coding style baseline.
- **Integration role**: Ensures cross-file readability and predictable class/interface patterns in C portions of shell stack.
- **Risks**: Mixed legacy/new style during edits; incorrect callback/vfunc naming can reduce discoverability; misuse of GLib legacy allocation/type patterns may conflict with current conventions.
- **Study notes**: This doc is prescriptive for new code and encourages opportunistic cleanup of touched old code.

## `sources/desktop/gnome-shell/docs/commit-messages.md`
- **Purpose**: Commit message policy supplement for gnome-shell/mutter.
- **Important symbols/config**: Subject topic prefixes (`overview:`, `st/actor:`, `js`); full-URL references; `Closes:` preferred for auto-close; `Fixes:` tag generation via `git show -s --pretty='format:Fixes: %h ("%s")' <COMMIT>` and `git config --global alias.fixes ...`; avoid manual `Part-of:`.
- **Dependencies**: GNOME handbook guidance; Git/GitLab workflow semantics.
- **Integration role**: Maintains history quality, traceability, and automated issue linkage.
- **Risks**: Shorthand issue refs (`#1234`) lose context outside GitLab UI; wrong close/fixes usage can misstate regression lineage.
- **Study notes**: Strong bias toward verbose rationale in commit body over minimal messages.

## `sources/desktop/gnome-shell/docs/debugging.md`
- **Purpose**: Entry-point debugging techniques across JS/C boundary and live session troubleshooting.
- **Important symbols/config**: Looking Glass access (`Alt+F2` -> `lg`); gdb helper `gjs_dumpstack()`; `SHELL_DEBUG` values `backtrace-warning`, `backtrace-segfault`; JS probe `console.trace(...)`; multi-host/screen workflow for attaching gdb to live shell.
- **Dependencies**: gdb, gjs integration, GNU screen, SSH, GNOME session process model.
- **Integration role**: Practical debug escalation path from lightweight JS inspection to process-level native debugging.
- **Risks**: Attaching gdb freezes the entire session when stopped; typo in doc (“proces”) suggests minor maintenance drift but not semantic impact.
- **Study notes**: Keep a second control channel ready before live attach; prefer non-invasive stacktrace options first.

## `sources/desktop/gnome-shell/docs/js-coding-style.md`
- **Purpose**: Comprehensive JavaScript style and architecture conventions for GNOME Shell code.
- **Important symbols/config**: 4-space indent, mandatory semicolons, import block separation/sorting, `const`/`let` only, ES6 classes vs `GObject.registerClass`, `_delegate` semantics, animation APIs (`actor.ease`, `actor.ease_property`), global translation `_` via `environment.js`.
- **Dependencies**: gjs, GI modules (`gi://...`), Clutter/St/GObject, gettext setup.
- **Integration role**: Defines consistency and correctness rules for most shell UI/business logic (JS-heavy codebase).
- **Risks**: Missing `_delegate` breaks DnD/drop target behavior; improper closure binding breaks `this`; mixing procedural and functional patterns can degrade maintainability.
- **Study notes**: Import discipline and class model choice are key review hotspots; doc includes legacy/deprecation context (`actor` wrapper).

## `sources/desktop/gnome-shell/docs/looking-glass.md`
- **Purpose**: User guide for GNOME Shell’s integrated inspector/debugger UI.
- **Important symbols/config**: Pane model (Evaluator, Windows, Extensions, Actors, Flags, Picker); evaluator result refs (`it`, `r(number)`), dynamic imports (`await import(...)`), dconf history key `/org/gnome/shell/looking-glass-history`, animation slowdown via `St.Settings.get().slow_down_factor`.
- **Dependencies**: Running GNOME Shell session; JS runtime with pre-imported modules.
- **Integration role**: Fast interactive introspection tool that complements code-level debugging docs.
- **Risks**: Evaluator can execute arbitrary JS affecting live session state; aggressive actor experiments may disrupt UI behavior temporarily.
- **Study notes**: Useful for rapid prototyping/inspection of actor tree and extension state without restart cycles.

## `sources/desktop/gnome-shell/docs/newcomers-contribution-guide.md`
- **Purpose**: Onboarding guidance for first-time contributors (style, commits, MR hygiene).
- **Important symbols/config**: References to merged MRs, JS style doc, commit message doc, GNOME handbook; recommended history-edit workflow (`git rebase -i`, `git commit --amend`, fixup/squash); warning about GitLab “Apply Suggestion” creating extra commits.
- **Dependencies**: Git/GitLab contribution workflow; existing project docs.
- **Integration role**: Social/process layer that reduces review friction and aligns newcomer contributions with maintainer expectations.
- **Risks**: New contributors may overuse suggestion commits or submit noisy history if rebase/squash discipline is missed.
- **Study notes**: Emphasizes “commit series as narrative,” aligning with project preference for readable history over post-hoc MR-only context.

