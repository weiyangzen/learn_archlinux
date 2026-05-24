# Research: sources/virtualization-containers/runc/man/runc-checkpoint.8.md

Source group: `group-037051-1958e8713645`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/runc/man/README.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/README.md)
- Purpose: entry note for runc manpage sources; states docs are Markdown and generated into `man8/`.
- Important symbols/config: canonical build command is `./md2man-all.sh`.
- Dependencies: implicit dependency on the generator script and its toolchain.
- Integration role: top-level onboarding for maintainers editing man docs.
- Risks: minimal; if script behavior changes, README can become stale.
- Study notes: treat this file as the starting point for manpage maintenance workflow.

## [sources/virtualization-containers/runc/man/md2man-all.sh](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/md2man-all.sh)
- Purpose: batch-convert `*.md` man sources into sectioned man outputs (`manN/`).
- Important symbols/config: `set -e`; resolves script dir via `readlink -f "${BASH_SOURCE[0]}"`; `-q` disables verbose tracing; filename parser expects `name.section.md`.
- Dependencies: `bash`, `readlink`, `basename`, `mkdir`, and `go-md2man`.
- Integration role: build step tying all command markdown pages into installable man artifacts.
- Risks: exits `0` when `go-md2man` missing (can hide CI/doc build failures); skips files not matching `xxxx.N.md` pattern by design.
- Study notes: section number is inferred from filename suffix (e.g., `.8.md` -> `man8/`).

## [sources/virtualization-containers/runc/man/runc-checkpoint.8.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/runc-checkpoint.8.md)
- Purpose: documents `runc checkpoint` for CRIU-based container state capture.
- Important symbols/config: key flags include `--image-path`, `--work-path`, `--pre-dump`, `--lazy-pages`, `--manage-cgroups-mode`, `--empty-ns`, `--auto-dedup`.
- Dependencies: strong dependency on `criu` features/options and compatible kernel/container setup.
- Integration role: part of migration/checkpoint-restore operational flow with `runc-restore`.
- Risks: options like `--tcp-established`, `--shell-job`, `--file-locks` widen restore surface and may impact correctness/security; typo in link text (`--tcp-establised`) indicates doc quality drift.
- Study notes: checkpoint semantics vary by workload type; pair this page with `runc-restore.8.md` and CRIU docs.

## [sources/virtualization-containers/runc/man/runc-create.8.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/runc-create.8.md)
- Purpose: defines `runc create` as container instantiation from bundle without starting it.
- Important symbols/config: `--bundle`, `--console-socket`, `--pid-file`, `--no-pivot`, `--no-new-keyring`, `--preserve-fds`.
- Dependencies: OCI bundle with `config.json` and rootfs; optional UNIX socket consumer for console FD passing.
- Integration role: first half of split lifecycle (`create` then `start`).
- Risks: `--no-pivot` explicitly warns about security risk; keyring inheritance can leak context if used casually.
- Study notes: contrasts directly with `runc run` (combined create+start).

## [sources/virtualization-containers/runc/man/runc-delete.8.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/runc-delete.8.md)
- Purpose: removes container state/resources, optionally forcing kill first.
- Important symbols/config: `--force/-f` sends `SIGKILL` before cleanup.
- Dependencies: container ID and runtime state managed under runc root.
- Integration role: terminal cleanup step in lifecycle, especially for detached/exited containers.
- Risks: force deletion is destructive to running workloads.
- Study notes: example emphasizes normal stopped-container cleanup path.

## [sources/virtualization-containers/runc/man/runc-events.8.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/runc-events.8.md)
- Purpose: describes streaming/one-shot runtime stats and event output.
- Important symbols/config: `--interval` (default `5s`), `--stats` for single snapshot.
- Dependencies: runtime metrics/event plumbing from runc/cgroups.
- Integration role: observability endpoint for operators and higher-level tooling.
- Risks: continuous mode can be noisy or costly if polled too aggressively.
- Study notes: choose `--stats` for scripts requiring deterministic single output.

## [sources/virtualization-containers/runc/man/runc-exec.8.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/runc-exec.8.md)
- Purpose: documents process injection into an existing container.
- Important symbols/config: dual mode via CLI args or `--process/-p process.json`; control flags include `--user`, `--env`, `--tty`, `--cgroup`, `--ignore-paused`, `--preserve-fds`.
- Dependencies: OCI process schema for `process.json`; cgroup v1/v2 behavior differences noted.
- Integration role: day-2 operations (debugging, ad-hoc task execution, sidecar-like process runs).
- Risks: privilege/capability options (`--cap`, `--no-new-privs`, LSM labels) can weaken isolation if misused; paused-container behavior is subtle.
- Study notes: exit status mirrors spawned command unless detached; read cgroup fallback note carefully for v2 semantics.

## [sources/virtualization-containers/runc/man/runc-kill.8.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/runc-kill.8.md)
- Purpose: sends signals to container init process.
- Important symbols/config: default signal is `SIGTERM`; accepts name or numeric signal.
- Dependencies: host signal model (`kill -l` semantics).
- Integration role: operational control for stop/terminate escalation.
- Risks: signal targeting only init process may not match user expectations for all child behavior.
- Study notes: `SEE ALSO` references `runc(1)` while rest of set is section 8, likely a doc inconsistency.

## [sources/virtualization-containers/runc/man/runc-list.8.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/runc-list.8.md)
- Purpose: lists known containers under a given runc root.
- Important symbols/config: `--format/-f table|json`, `--quiet/-q`; global `--root` impacts result set.
- Dependencies: container state store under configured root path.
- Integration role: inventory/inspection command used by other operational flows.
- Risks: example for non-default root appears to omit `list` subcommand (`runc --root /tmp/myroot`), potential reader confusion.
- Study notes: JSON output is richer and better for automation.

## [sources/virtualization-containers/runc/man/runc-pause.8.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/runc-pause.8.md)
- Purpose: suspends all processes in a container.
- Important symbols/config: single required argument `_container-id_`.
- Dependencies: runtime/cgroup freezer support as implemented by runc.
- Integration role: lifecycle control paired with `resume`.
- Risks: paused state can block expected behavior of other commands unless explicitly handled.
- Study notes: intentionally minimal page; rely on `list` for status checks before/after.

## [sources/virtualization-containers/runc/man/runc-ps.8.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/runc-ps.8.md)
- Purpose: wrapper around host `ps` filtered to container processes.
- Important symbols/config: `--format/-f table|json`; JSON mode returns only PID array.
- Dependencies: host `ps(1)` behavior and stable PID-column parsing.
- Integration role: process introspection for debugging and scripting.
- Risks: filtering can break with certain `ps` column layouts; host PIDs may surprise users expecting namespace PIDs; typo (`gnored`) suggests editorial drift.
- Study notes: avoid complex `ps` custom formats if you need reliable filtering.

## [sources/virtualization-containers/runc/man/runc-restore.8.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/runc-restore.8.md)
- Purpose: restores container from CRIU checkpoint.
- Important symbols/config: restore path/config flags mirror checkpoint (`--image-path`, `--work-path`, `--manage-cgroups-mode`, `--lazy-pages`), plus `--lsm-profile`, `--lsm-mount-context`.
- Dependencies: CRIU artifacts, matching bundle/rootfs assumptions, optional LSM (SELinux/AppArmor) policies.
- Integration role: second half of checkpoint/restore and migration workflow.
- Risks: cgroup restore across different target paths needs coordinated `ignore` mode on both checkpoint and restore; `--no-pivot`/`--no-subreaper` change safety/process handling; typo `apparamor` in docs.
- Study notes: this page contains critical caveat text for cross-cgroup restore; treat it as operationally sensitive.

## [sources/virtualization-containers/runc/man/runc-resume.8.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/runc-resume.8.md)
- Purpose: resumes previously paused container processes.
- Important symbols/config: single `_container-id_`.
- Dependencies: prior paused state.
- Integration role: counterpart to `pause`, restoring execution.
- Risks: limited detail; operational tooling should verify status transitions explicitly.
- Study notes: paired reading with `runc-pause` is enough for baseline lifecycle semantics.

## [sources/virtualization-containers/runc/man/runc-run.8.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/runc-run.8.md)
- Purpose: combined create+start fast path.
- Important symbols/config: lifecycle-affecting flags include `--detach`, `--pid-file`, `--keep`, `--no-pivot`, `--no-new-keyring`, `--preserve-fds`.
- Dependencies: valid OCI bundle and optional console socket wiring.
- Integration role: most common single-command container launch entrypoint.
- Risks: `--keep` requires explicit later cleanup (`runc delete`) and can leave artifacts; `--no-pivot` security warning applies.
- Study notes: useful to compare with `create`/`start` split for supervisor-managed flows.

## [sources/virtualization-containers/runc/man/runc-spec.8.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/runc-spec.8.md)
- Purpose: generates starter `config.json` OCI spec.
- Important symbols/config: `--bundle`, `--rootless` (explicitly distinct from global `--rootless`).
- Dependencies: OCI config semantics; optional external tools (`jq`, `sed`, `docker`, `oci-runtime-tool`) in examples.
- Integration role: authoring/bootstrap step before `run/create/start`.
- Risks: generated config is not production-ready by default; example assumes shell/tools and container image contents.
- Study notes: this page is tutorial-heavy and clarifies common beginner pitfalls around `process.args`.

## [sources/virtualization-containers/runc/man/runc-start.8.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/runc-start.8.md)
- Purpose: starts a previously created container.
- Important symbols/config: minimal interface, only `_container-id_`.
- Dependencies: prior successful `runc create` and valid `config.json`.
- Integration role: second step in two-phase start model.
- Risks: no options documented here, so behavior control belongs to create-time config/options.
- Study notes: concise by design; defer option study to `create` and global `runc` docs.

## [sources/virtualization-containers/runc/man/runc-state.8.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/runc-state.8.md)
- Purpose: emits container state in JSON.
- Important symbols/config: requires `_container-id_`; output contract is JSON-form state.
- Dependencies: runtime state store availability.
- Integration role: machine-readable status endpoint for orchestration/scripting.
- Risks: schema details are not documented here, so consumers should validate against actual runtime output/version.
- Study notes: pair with `list -f json` for broader inventory + per-container detail workflows.

## [sources/virtualization-containers/runc/man/runc-update.8.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/runc-update.8.md)
- Purpose: changes runtime resource constraints for running containers.
- Important symbols/config: supports per-flag tuning or bulk JSON via `--resources/-r` (file or stdin `-`); when `-r` is used, other flags are ignored.
- Dependencies: cgroup controllers and kernel support for specified resource knobs.
- Integration role: day-2 performance/resource governance hook.
- Risks: conflicting expectations if users pass both `-r` and flags; resource keys/availability vary by platform/cgroup version; JSON example formatting is rough and could mislead copy-paste.
- Study notes: strong candidate for automated validation in wrappers because option interactions are easy to misuse.

## [sources/virtualization-containers/runc/man/runc.8.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/runc/man/runc.8.md)
- Purpose: top-level CLI manpage for runc runtime, command catalog, and global options.
- Important symbols/config: global flags `--root`, `--systemd-cgroup`, `--rootless`, logging options; documents full subcommand set and lifecycle framing via OCI bundle (`config.json` + rootfs).
- Dependencies: OCI runtime spec compliance expectations; host tmpfs/runtime dir behavior; optional systemd cgroup integration.
- Integration role: umbrella reference connecting all subcommand manpages and shared runtime context.
- Risks: global `--rootless` semantics can be confused with `runc spec --rootless`; wrong `--root` placement or storage backing can cause operational issues.
- Study notes: use this file as index; then deep-dive into per-command pages for edge-case flags and warnings.

