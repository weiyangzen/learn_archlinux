# Research: sources/desktop/plasma-workspace/startkde/systemd/kde-systemd-start-condition.cpp

Source group: `group-013162-1c51ec4394d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/startkde/systemd/CMakeLists.txt`

**Purpose**
- Installs Plasma systemd user target unit files and builds/installs a helper binary used for autostart condition checks.

**Important symbols/config**
- `install(FILES ... DESTINATION ${KDE_INSTALL_SYSTEMDUSERUNITDIR})`: deploys user-unit targets (`plasma-core`, `plasma-workspace`, `-wayland`, `-x11`).
- `add_executable(kde-systemd-start-condition ...)`: defines condition-check helper.
- `target_link_libraries(... KF6::ConfigCore KF6::Service PlasmaAutostart)`: ties helper to KDE config/service APIs plus autostart logic.
- `install(TARGETS ... DESTINATION ${KDE_INSTALL_BINDIR})`: makes helper available in user PATH/bin dir.

**Dependencies**
- Build-time: KDE Frameworks 6 components (`ConfigCore`, `Service`) and internal `PlasmaAutostart`.
- Runtime integration depends on systemd user unit directory being correctly configured.

**Integration role**
- Connects startup unit definitions and condition-check executable into install artifacts so Plasma session startup can be orchestrated by systemd.

**Risks**
- Incorrect install dir variables would break unit discovery or helper invocation.
- Missing link deps would fail build or break autostart condition evaluation.

**Study notes**
- Confirm where `kde-systemd-start-condition` is referenced from service units in adjacent directories.

---

## FILE: `sources/desktop/plasma-workspace/startkde/systemd/README.md`

**Purpose**
- Documents intended startup model and ordering semantics for Plasma’s systemd-targeted session boot.

**Important symbols/config**
- Core targets: `plasma-core.target`, `plasma-workspace@.target` (described as template), `graphical-session.target`.
- Variant handling: workspace target suffix selects X11 vs Wayland startup path.
- Explicit warning: `Wants=`/`WantedBy=` do not define execution order; `Before=`/`After=` do.

**Dependencies**
- Relies on systemd target/unit dependency and ordering behavior.
- Assumes desktop-specific services attach to Plasma targets.

**Integration role**
- Acts as maintainers’ contract for adding services and preserving correct env/setup/runtime phases.

**Risks**
- Misunderstanding `Wants` vs `Before/After` can produce race/order bugs.
- New service authors may forget `After=plasma-core.target` when env vars are required.

**Study notes**
- README references `plasma-workspace@.target`, while installed file list here uses concrete targets; verify how template mapping is handled in this branch.

---

## FILE: `sources/desktop/plasma-workspace/startkde/systemd/kde-systemd-start-condition.cpp`

**Purpose**
- CLI utility that evaluates KDE autostart condition strings and exits with systemd-friendly status.

**Important symbols/config**
- `XDG_CURRENT_DESKTOP` gate: returns success (`0`) when not KDE, intentionally avoiding duplicate launches under other DEs.
- `--condition` option expects `rcfile:group:entry:default` format.
- `PlasmaAutostart::isStartConditionMet(...)` is the core decision point.
- Exit codes: `0` condition met / non-KDE; `1` condition unmet; `255` for missing required arg (`showHelp` path).

**Dependencies**
- Qt Core (`QCoreApplication`, `QCommandLineParser`).
- Internal `PlasmaAutostart` module.
- KDE framework libs via CMake linking.

**Integration role**
- Bridges legacy `.desktop` autostart-condition semantics into systemd unit start conditions.

**Risks**
- Behavior depends on correct `XDG_CURRENT_DESKTOP` formatting; unexpected values could bypass intended checks.
- Condition string schema is positional; malformed inputs may silently evaluate false depending on parser behavior inside `PlasmaAutostart`.

**Study notes**
- Check callers to see whether failure (`1`) is wired via `ExecCondition=` or similar unit directive.

---

## FILE: `sources/desktop/plasma-workspace/startkde/systemd/plasma-core.target`

**Purpose**
- Defines “core” Plasma session phase that prepares essential services and pre-session environment.

**Important symbols/config**
- `Wants=` includes core services (`plasmashell`, `kcminit`, `kded6`, `ksmserver`, etc.) and `graphical-session-pre.target`.
- `After=graphical-session-pre.target` and `After=plasma-kwin_wayland.service` enforce order constraints.
- `RefuseManualStart=yes`, `StopWhenUnneeded=true`: lifecycle is dependency-driven, not user-invoked.

**Dependencies**
- Soft dependency fan-out via `Wants` to multiple Plasma user services.
- Ordering tie to Wayland KWin service in this target.

**Integration role**
- Serves as prerequisite target required by `plasma-workspace.target`; provides baseline startup phase before full workspace/runtime stage.

**Risks**
- Heavy use of `Wants` can mask partial failures (session may continue with missing services).
- Hardcoded `After=plasma-kwin_wayland.service` may create asymmetric behavior relative to X11 path if not compensated elsewhere.

**Study notes**
- Compare with X11-specific target flow to confirm equivalent compositor/window-manager readiness guarantees.

---

## FILE: `sources/desktop/plasma-workspace/startkde/systemd/plasma-workspace-wayland.target`

**Purpose**
- Wayland-specific workspace wrapper target binding generic workspace startup to Wayland KWin.

**Important symbols/config**
- `Requires=plasma-workspace.target`: full workspace target is mandatory.
- `Requires=plasma-kwin_wayland.service` + `BindsTo=plasma-kwin_wayland.service`: ties target health/lifecycle to Wayland compositor service.

**Dependencies**
- Strong dependency on `plasma-kwin_wayland.service` availability.

**Integration role**
- Specializes session activation path for Wayland, ensuring workspace is coupled to KWin Wayland runtime.

**Risks**
- Compositor failure/stop can tear down bound target due to `BindsTo`, potentially ending session abruptly.
- Strict `Requires` increases startup fragility vs soft-fail behavior.

**Study notes**
- Validate whether restart policy of `plasma-kwin_wayland.service` is tuned to avoid cascading session drops.

---

## FILE: `sources/desktop/plasma-workspace/startkde/systemd/plasma-workspace-x11.target`

**Purpose**
- X11-specific workspace wrapper target connecting generic workspace startup to X11 window manager/session manager pieces.

**Important symbols/config**
- `Wants=plasma-kwin_x11.service`: prefers KWin X11 but not strictly required.
- `Requires=plasma-workspace.target`: generic workspace target is mandatory.
- `BindsTo=plasma-ksmserver.service`: ties target lifecycle to session manager.

**Dependencies**
- Mandatory workspace target; soft dependency on X11 KWin; hard lifecycle coupling to `ksmserver`.

**Integration role**
- Provides X11 variant activation semantics distinct from Wayland target dependency strategy.

**Risks**
- Mixed strictness (`Wants` for KWin, `BindsTo` for ksmserver) can create nuanced failure modes.
- If `ksmserver` exits unexpectedly, bound target may stop even when other services are healthy.

**Study notes**
- Contrast with Wayland target: X11 does not `Require` KWin, indicating potentially more permissive compositor startup behavior.

---

## FILE: `sources/desktop/plasma-workspace/startkde/systemd/plasma-workspace.target`

**Purpose**
- Main Plasma workspace runtime target aggregating session services and coordinating transition to `graphical-session.target`.

**Important symbols/config**
- `Requires=plasma-core.target` and `Requires=graphical-session.target`: strong coupling to core phase and graphical session target.
- Extensive `Wants=` runtime services (powerdevil, polkit agent, baloo, kwallet-pam, global accel, autostart target, etc.).
- Ordering controls: `Before=graphical-session.target`, `Before=xdg-desktop-autostart.target`, plus explicit startup ordering for sound/restore-session.
- Lifecycle flags: `RefuseManualStart=yes`, `StopWhenUnneeded=true`.
- `BindsTo=graphical-session.target`: tied shutdown behavior.

**Dependencies**
- Mix of hard (`Requires`, `BindsTo`) and soft (`Wants`) dependencies across core and runtime services.
- Integrates with `xdg-desktop-autostart.target` for freedesktop autostart stage.

**Integration role**
- Central orchestrator for “workspace fully up” milestone before handing off to broader graphical session completion.

**Risks**
- Dense dependency graph may hide order regressions when adding services without explicit `After/Before`.
- `Requires` on `graphical-session.target` while also `Before` it is subtle and can confuse maintainers without systemd ordering expertise.

**Study notes**
- When adding services, decide deliberately between `Wants` and `Requires`; use explicit order directives rather than assuming dependency implies order.

