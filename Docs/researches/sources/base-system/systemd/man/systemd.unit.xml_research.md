# Research: sources/base-system/systemd/man/systemd.unit.xml

Source group: `group-008458-eb8187671997`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/man/systemd.unit.xml`
**Purpose**
- Canonical manpage source for `systemd.unit(5)`: shared unit-file semantics across all unit types (`.service`, `.socket`, `.mount`, etc.).
- Defines how unit metadata, dependencies, loading, override layering, install-time linking, and conditional execution work.

**Important symbols/configuration**
- Core sections: `[Unit]` and `[Install]`.
- High-impact directives: `Wants=`, `Requires=`, `Requisite=`, `BindsTo=`, `PartOf=`, `Upholds=`, `Conflicts=`, `Before=`, `After=`, `OnFailure=`, `OnSuccess=`, `DefaultDependencies=`, `CollectMode=`, start-limit and timeout controls.
- Condition/assert framework: `Condition…=` (skip job) vs `Assert…=` (fail job), with extensive host/runtime predicates.
- Install directives: `Alias=`, `WantedBy=`, `RequiredBy=`, `UpheldBy=`, `Also=`, `DefaultInstance=`.
- Specifier table (`%i`, `%n`, `%p`, `%f`, `%t`, etc.) and unit-name escaping/templating rules.
- Load-path precedence tables for system and user managers, plus drop-in precedence and top-level `type.d/` behavior.

**Dependencies**
- Heavy cross-linking to type-specific manpages (`systemd.service(5)`, `systemd.socket(5)`, …), plus `systemctl(1)`, `systemd.generator(7)`, `systemd.syntax(7)`, `systemd.time(7)`.
- XML includes (`standard-conf.xml`, `standard-specifiers.xml`, `version-info.xml`) indicate shared doc fragments/version annotations.

**Integration role**
- Acts as the normative contract layer between unit authors, `systemctl enable/disable` link mechanics, and runtime dependency/job engine behavior.
- Central reference for how unit definitions from package, admin, runtime, and generator sources merge.

**Risks**
- Common operator errors: treating requirement deps as ordering deps; forgetting `After=`/`Before=`.
- Drop-in and alias precedence is subtle (name truncation hierarchy, alias + instance/template interactions).
- `CollectMode=inactive-or-failed` can discard failure diagnostics sooner.
- Broad `type.d/` drop-ins can unintentionally affect all units of a type.
- Conditions/asserts do not produce normal unit-state transitions, which can confuse troubleshooting.

**Study notes**
- Keep a mental split: requirement deps, ordering deps, trigger/propagation deps are orthogonal.
- For safe customization, prefer drop-ins; full unit copy only when dependency removal is required.
- Pair this file with `systemd.service(5)` for unit-type specifics and `systemctl show` property inverses table for graph debugging.

---

## `sources/base-system/systemd/man/systemd.v.xml`
**Purpose**
- Defines `.v/` “versioned resource directory” semantics (`systemd.v(7)`), introduced in v256.
- Lets callers pass a versioned path and have systemd pick the newest suitable artifact automatically.

**Important symbols/configuration**
- Two supported path forms:
  - `NAME.SUFFIX.v/` directory form.
  - `PATH.v/NAME___.SUFFIX` triple-underscore selector form.
- Filename variable-part parsing supports:
  - UAPI version ordering.
  - Optional architecture qualifier.
  - Optional boot-attempt counters (`+LEFT` or `+LEFT-DONE`), with `LEFT=0` deprioritized.
- Tooling: `systemd-vpick(1)` for CLI resolution.

**Dependencies**
- Relies on UAPI version format spec.
- Ties to `ConditionArchitecture=` vocabulary from `systemd.unit(5)`.
- Consumed by components accepting image/root paths (`systemd-nspawn`, `systemd-dissect`, `RootImage=`/`RootDirectory=` in `systemd.exec(5)`).

**Integration role**
- Provides rollout/update-friendly image selection without hardcoding exact filenames.
- Aligns with boot assessment workflows by encoding retries in filename metadata.

**Risks**
- Strict naming conventions; small format drift can exclude files from selection.
- Architecture mismatch silently filters candidates.
- `tries-left=0` entries can cause older versions to be selected instead of latest-by-version.
- Operational complexity if rename-based counter updates are not coordinated.

**Study notes**
- Treat `.v/` as policy-driven indirection layer: version + architecture + health counters.
- Validate candidate resolution with `systemd-vpick` in CI/scripts before deployment.

---

## `sources/base-system/systemd/man/systemd.xml`
**Purpose**
- Top-level manpage source for `systemd(1)`: manager lifecycle, unit/job model, boot/shutdown behavior, signals, environment, kernel cmdline, credentials, readiness protocol, and debug options.

**Important symbols/configuration**
- Execution modes: PID 1 system manager vs per-user manager.
- Core concepts: unit types, dependency graph, transaction/job queue, minimal unit residency/GC.
- Signal interface (`SIGTERM`, `SIGINT`, `SIGRTMIN+N`, etc.) mapped to manager actions.
- Kernel cmdline controls (`systemd.unit=`, logging knobs, crash behavior, watchdog toggles, locale, credentials, minimum uptime).
- Env controls (`SYSTEMD_UNIT_PATH`, logging env vars, XDG vars, notify/socket activation env).
- Readiness and supervisor protocol extensions (`X_SYSTEMD_*` notification fields).
- System credential ingestion sources (SMBIOS, fw_cfg, kernel cmdline, stub, initrd handoff).

**Dependencies**
- Central hub linking to `systemd.unit(5)`, `systemctl(1)`, `systemd.exec(5)`, `systemd.special(7)`, D-Bus interfaces, credential docs, generator docs, and kernel/man-pages topics.
- Uses shared XML includes for option/version/common variable text.

**Integration role**
- Defines runtime contract between PID 1, user managers, services, container/VM supervisors, and admin tooling.
- Bridges configuration layers (kernel cmdline, manager config, env vars, unit files) and clarifies precedence.

**Risks**
- Misuse of crash/debug cmdline options (`crash_shell`, aggressive crash actions) can weaken safety/security.
- Passing credentials via kernel cmdline risks disclosure (`/proc/cmdline` visibility).
- Immediate-action signals (`SIGRTMIN+13..17`) are high-impact and bypass normal shutdown flow.
- Misreading `--test` output as complete runtime behavior can mislead boot diagnostics.

**Study notes**
- Use this as architecture map, then dive into specialized manpages for exact semantics.
- For production hardening, pay attention to precedence rules across kernel cmdline, config files, CLI options, and environment.

