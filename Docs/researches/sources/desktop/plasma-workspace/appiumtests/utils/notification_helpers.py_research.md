# Research: sources/desktop/plasma-workspace/appiumtests/utils/notification_helpers.py

Source group: `group-012420-0024f6db366e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/appiumtests/utils/GLibMainLoopThread.py`

- **Purpose:** Runs a GLib main loop on a dedicated Python thread so tests can process GLib/D-Bus events without blocking main test flow.
- **Important symbols/config:**
  - `GLibMainLoopThread(threading.Thread)`
  - `self.loop = GLib.MainLoop()`
  - `self.failSafeTimer = threading.Timer(60, self.loop.quit)` as a hard stop.
  - `process_events()` classmethod pumps pending events via `GLib.MainContext`.
- **Dependencies:** Python `threading`, `time`, `gi.repository.GLib`.
- **Integration role:** Utility for tests/helpers that need asynchronous GLib event handling (notably notification/D-Bus interactions).
- **Risks:**
  - `loop` is declared as a class attribute but assigned on instances; `process_events()` uses `cls.loop`, so instance-created loops may not be observed as intended.
  - 60s fail-safe may hide hangs by force-quitting loop rather than surfacing root cause.
  - Event pumping loop runs only up to 4 attempts with sleep; timing-sensitive behavior may still flake.
- **Study notes:** Verify whether callers use `instance.process_events()` or class call; if class call is expected, class/instance loop ownership should be audited.

## `sources/desktop/plasma-workspace/appiumtests/utils/__init__.py`

- **Purpose:** Package export surface for appium test utilities.
- **Important symbols/config:**
  - Re-exports constants, base test classes, process helpers, notification helper, and `GLibMainLoopThread`.
  - `__all__` defines stable import API.
- **Dependencies:** Internal sibling modules only.
- **Integration role:** Single import point for tests (`from utils import ...`) to reduce direct module coupling.
- **Risks:**
  - Export list drift risk if modules evolve and `__all__` is not updated.
  - Mixed SPDX years/licenses across modules may require policy awareness in downstream reuse.
- **Study notes:** Good place to detect intended public API boundary for this utility package.

## `sources/desktop/plasma-workspace/appiumtests/utils/base_test.py`

- **Purpose:** Shared `unittest` base classes for Appium-driven Plasma UI tests (`plasmawindowed` applets and `kcmshell` KCMs).
- **Important symbols/config:**
  - `_filter_fatal_warnings(environ)` removes `QT_FATAL_WARNINGS` unless `KDECI_BUILD` is set.
  - `PlasmaAppletTest` with required class var `widget_id`.
  - `KCMTest` with required class var `kcm_id`.
  - Appium capabilities:
    - `app` command (`plasmawindowed -p org.kde.plasma.nano ...` / `kcmshell6 ...`)
    - implicit timeout from `DEFAULT_IMPLICIT_TIMEOUT`
    - forced locale `LC_ALL=en_US.UTF-8`
  - Failure screenshot naming in `tearDown`.
  - Teardown process-wait loop controlled by `PROCESS_WAIT_ITERATIONS`/`PROCESS_WAIT_INTERVAL`.
- **Dependencies:** `appium` Python client, `unittest`, `subprocess`, `time`, local constants, runtime binaries (`plasmawindowed`, `kquitapp6`, `kcmshell6`, `pidof`).
- **Integration role:** Core test harness all concrete applet/KCM tests likely subclass.
- **Risks:**
  - Relies on private-ish `self._outcome.result`; behavior can vary across Python/unittest internals.
  - `kquitapp6`/`pidof` command availability is environment-sensitive.
  - Hardcoded Close button locator in `KCMTest.tearDownClass()` is UI-string/accessibility dependent and may be brittle.
  - Process polling has fixed retry budget; slow CI shutdown may cause intermittent failures.
- **Study notes:** This file encodes lifecycle contract for all tests; changes here have broad blast radius.

## `sources/desktop/plasma-workspace/appiumtests/utils/constants.py`

- **Purpose:** Central constants for Appium test runtime defaults.
- **Important symbols/config:**
  - `APPIUM_SERVER_URL = "http://127.0.0.1:4723"`
  - `KDE_VERSION = 6`
  - `DEFAULT_IMPLICIT_TIMEOUT = 10000` (ms in Appium capability context)
  - `DEFAULT_WAIT_TIMEOUT = 10`
  - `PROCESS_WAIT_ITERATIONS = 10`
  - `PROCESS_WAIT_INTERVAL = 1.0`
- **Dependencies:** None.
- **Integration role:** Shared config source used by base tests and process helpers to keep behavior consistent.
- **Risks:**
  - Implicit unit assumptions (ms vs s) can be misread by maintainers.
  - Fixed localhost Appium URL assumes local server topology.
- **Study notes:** Small but high-leverage file; parameter tuning here changes suite-wide stability/performance.

## `sources/desktop/plasma-workspace/appiumtests/utils/notification_helpers.py`

- **Purpose:** Sends desktop notifications over D-Bus for test scenarios.
- **Important symbols/config:**
  - D-Bus constants: `BUS_NAME`, `OBJECT_PATH`, `IFACE_NAME` for `org.freedesktop.Notifications`.
  - `send_notification(data, session_bus=None) -> int`
  - Marshals `Notify` args with `GLib.Variant("(susssasa{sv}i)", ...)`.
  - Uses sync call timeout `5000` ms.
- **Dependencies:** `gi` with `Gdk 4.0` version requirement, `Gio`, `GLib`, D-Bus session bus.
- **Integration role:** Helper for tests that need to trigger/validate notification workflows.
- **Risks:**
  - Several `# type: ignore` casts hide schema/type mismatches in input `data`.
  - `call_sync` can block and raise if bus/service unavailable; no local error wrapping.
  - `gi.require_version('Gdk','4.0')` appears unused directly in module and may enforce unnecessary runtime dependency.
- **Study notes:** Input contract is de facto dynamic; worth documenting expected keys/types where used by tests.

## `sources/desktop/plasma-workspace/appiumtests/utils/process_helpers.py`

- **Purpose:** Encapsulates process shutdown/wait logic used in tests.
- **Important symbols/config:**
  - `quit_plasmawindowed()` invokes `kquitapp{KDE_VERSION} plasmawindowed`.
  - `wait_for_process_exit(process_name)` polls `pidof` with retry/sleep from constants.
  - `cleanup_plasmawindowed()` composes both helpers.
- **Dependencies:** `subprocess`, `time`, local constants, system binaries (`kquitapp6`, `pidof`).
- **Integration role:** Reusable process control outside base class logic; avoids duplicated teardown code.
- **Risks:**
  - No explicit failure if process never exits; loop just ends silently.
  - Assumes `pidof` semantics and availability across environments.
- **Study notes:** Behavior mirrors `base_test.py` teardown pattern; candidate for consolidation if duplication grows.

