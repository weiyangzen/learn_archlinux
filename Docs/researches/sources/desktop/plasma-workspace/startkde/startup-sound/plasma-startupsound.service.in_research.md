# Research: sources/desktop/plasma-workspace/startkde/startup-sound/plasma-startupsound.service.in

Source group: `group-013161-136c3b8067a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/startkde/startup-sound/CMakeLists.txt`

- **Purpose:** Builds and installs a small helper executable (`plasma-startup-sound`) plus a user systemd unit template to play KDE startup sound during session init.
- **Important symbols/config:**
  - `startup_sound_SRCS` contains `main.cpp`.
  - `ecm_qt_declare_logging_category(... IDENTIFIER PLASMA_STARTUP_SOUND ...)` generates logging category wiring (`debug.h`).
  - Installs binary into `${KDE_INSTALL_FULL_LIBEXECDIR}`.
  - Installs configured `plasma-startupsound.service.in` into `${KDE_INSTALL_SYSTEMDUSERUNITDIR}`.
- **Dependencies:**
  - `Qt6::Core` for event loop/app basics.
  - `KF6::ConfigCore` + `KF6::Notifications` for KDE config + notifyrc lookup.
  - `Canberra::Canberra` for sound playback.
- **Integration role:** Connects runtime code to KDE packaging/runtime layout and user-systemd startup flow.
- **Risks:**
  - Missing `Canberra` or incorrect user unit install dir breaks startup sound feature silently at runtime.
  - Logging category generation is build-system-coupled; refactors must preserve macro invocation.
- **Study notes:** This target is intentionally minimal and libexec-installed (not user-facing CLI), indicating internal session component behavior.

---

### `sources/desktop/plasma-workspace/startkde/startup-sound/main.cpp`

- **Purpose:** Reads KDE notification config for `startkde`, checks global sound settings, resolves sound asset/theme fallback, and plays exactly one startup sound via libcanberra, then exits.
- **Important symbols/config:**
  - `KNotifyConfig("plasma_workspace", "startkde")` reads notify action/sound (`Action`, `Sound`).
  - `kdeglobals` group `Sounds` controls global enable and theme (`Enable`, `Theme`, default `"ocean"`).
  - Logging category `PLASMA_STARTUP_SOUND` is used for warnings/debug.
  - `canberraFinishCallback(...)` destroys `ca_context` and quits app via queued invocation on `qApp`.
  - Properties set for canberra include `CA_PROP_EVENT_ID`, `CA_PROP_CANBERRA_XDG_THEME_NAME`, optional `CA_PROP_MEDIA_FILENAME`, and cache control `"never"`.
- **Dependencies:**
  - Qt core (`QCoreApplication`, paths/url/file helpers, event dispatch).
  - KDE config/notification APIs (`KNotifyConfig`, `KSharedConfig`, `KConfigGroup`).
  - libcanberra C API (`ca_context_*`, `ca_proplist_*`).
- **Integration role:** Decouples startup sound playback from plasmashell startup path; behaves as a one-shot process suitable for systemd user unit execution.
- **Risks:**
  - `ca_proplist_create(&props)` return value is unchecked; potential null/invalid use path.
  - `ca_proplist_sets(...)` return values are unchecked; property setup failures may be silent.
  - `qScopeGuard` is used without explicit include in this file; currently may compile via transitive includes but can be brittle.
  - On `ca_context_play_full` failure, process returns immediately without explicit `ca_context_destroy(context)` (possible small leak on error path).
  - Fallback URL logic accepts non-local valid URLs; behavior depends on canberra backend support.
- **Study notes:** Code explicitly documents thread-safety concern: avoid destroying canberra context inside callback thread; uses queued lambda to main event loop.

---

### `sources/desktop/plasma-workspace/startkde/startup-sound/plasma-startupsound.service.in`

- **Purpose:** User systemd oneshot unit definition that executes startup sound helper during graphical session startup.
- **Important symbols/config:**
  - `After=graphical-session.target` sequences execution post graphical session target.
  - `Type=oneshot` matches single-run helper semantics.
  - `ExecStart=@CMAKE_INSTALL_FULL_LIBEXECDIR@/plasma-startup-sound` uses CMake-substituted install path.
  - `Slice=session.slice` places process in user session cgroup slice.
- **Dependencies:** Requires user systemd environment and installed helper at configured libexec path.
- **Integration role:** Runtime trigger point connecting desktop session startup to the binary built above.
- **Risks:**
  - Ordering only uses `After`; without `Wants/Requires`, execution depends on whichever unit enables/starts this service.
  - Path substitution errors or mismatched install layout will fail launch at runtime.
- **Study notes:** Unit is intentionally minimal, suggesting orchestration/enabling is handled elsewhere in startkde/plasma session setup.

