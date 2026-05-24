# Research: sources/input/libinput/doc/user/normalization-of-relative-motion.rst

Source group: `group-022655-ee0a40ffa4df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libinput/doc/user/404.rst`
- **Purpose:** Temporary redirect/placeholder page for renamed docs pages.
- **Important symbols/config:** `@TARGET@` substitution target; `:orphan:` avoids toctree warnings.
- **Dependencies:** Filled by Meson `configure_file()` in docs build.
- **Integration role:** Supports legacy URL migration during Sphinx page-name changes.
- **Risks:** Stale redirects if mapping list is not maintained.
- **Study notes:** Removal is intended once old links are no longer relevant.

## `sources/input/libinput/doc/user/absolute-axes.rst`
- **Purpose:** Explains absolute-coordinate device behavior and calibration in libinput.
- **Important symbols/config:** `libinput_event_*_get_*_transformed()`, calibration matrix APIs, rotation matrices.
- **Dependencies:** Cross-links to tablet support and motion normalization docs.
- **Integration role:** Defines caller/compositor responsibilities for coordinate transforms and output offsets.
- **Risks:** Misapplied calibration/rotation leads to systematic input mismatch.
- **Study notes:** Key distinction: libinput exposes mm-based coordinates, not normalized `[0..1]`.

## `sources/input/libinput/doc/user/absolute-coordinate-ranges.rst`
- **Purpose:** Troubleshooting/fixing bad touchpad axis ranges and resolution.
- **Important symbols/config:** `libinput measure touchpad-size`, `EVDEV_ABS_*`, DMI match strategy (`svn`/`pn`/`pvr`).
- **Dependencies:** systemd hwdb (`60-evdev.hwdb`), `udevadm`, kernel event codes.
- **Integration role:** Bridges libinput diagnostics to upstream hwdb corrections in systemd.
- **Risks:** Overly broad DMI matches can affect unrelated hardware.
- **Study notes:** Prefer minimal, verified match strings; only fix significant discrepancies.

## `sources/input/libinput/doc/user/architecture.rst`
- **Purpose:** High-level internal architecture guide for libinput contributors.
- **Important symbols/config:** contexts (`libinput_udev_create_context`, `libinput_path_create_context`), `evdev_device_create()`, dispatch interfaces, plugin pipeline.
- **Dependencies:** libudev/libevdev internals, device-type backends, filter subsystem.
- **Integration role:** Maps public API entrypoints to internal event flow and configuration plumbing.
- **Risks:** Internal details are explicitly unstable except context model.
- **Study notes:** Good orientation for where to patch: API shim vs `evdev.c` vs per-device backend vs filter.

## `sources/input/libinput/doc/user/building.rst`
- **Purpose:** Build/install/revert instructions for libinput and build-against guidance.
- **Important symbols/config:** Meson/Ninja flags (`-Ddocumentation=false`, `-Dtests=false`, etc.), distro commands.
- **Dependencies:** System package managers, Meson, Ninja, optional SELinux handling.
- **Integration role:** Operational docs for contributors/testers replacing system libinput.
- **Risks:** Manual install over system package can break sessions if uninstall/reinstall sequence is wrong.
- **Study notes:** Documentation build is optional; dependency section defers to generated per-distro list.

## `sources/input/libinput/doc/user/button-debouncing.rst`
- **Purpose:** Documents hardware button debouncing strategies.
- **Important symbols/config:** “bounce” (always on) and “spurious” (auto-enabled after fault detection) methods.
- **Dependencies:** Device event timing behavior; logging for detection.
- **Integration role:** Explains why release latency may occur and why behavior differs from accessibility debouncing.
- **Risks:** Bursty devices may be misdetected; recommends bug filing.
- **Study notes:** Scope is hardware fault masking, not user-motor accessibility filtering.

## `sources/input/libinput/doc/user/clickpad-softbuttons.rst`
- **Purpose:** Defines clickpad button-area and clickfinger behavior.
- **Important symbols/config:** `INPUT_PROP_BUTTONPAD`, software button zones, clickfinger finger-count mapping.
- **Dependencies:** Touchpad firmware capabilities and related options (middle emulation, tapping).
- **Integration role:** Reference for caller UX defaults and troubleshooting click semantics.
- **Risks:** Edge/sensor dead zones and firmware quirks can suppress intended clicks.
- **Study notes:** Finger history/location rules are strict; moving into zone does not retroactively qualify.

## `sources/input/libinput/doc/user/clickpad-with-right-button.rst`
- **Purpose:** Fix path for clickpads wrongly advertising physical right button.
- **Important symbols/config:** Quirk with `AttrEventCode=-BTN_RIGHT`, `MatchDMIModAlias`.
- **Dependencies:** Device quirks system and accurate device matching.
- **Integration role:** Removes warning/noise and future-proofs behavior.
- **Risks:** Incorrect match can disable real right button on other hardware.
- **Study notes:** Use `libinput record` and narrow `svn` + (`pn` or `pvr`) matching.

## `sources/input/libinput/doc/user/conf.py.in`
- **Purpose:** Sphinx configuration template for user docs.
- **Important symbols/config:** placeholders `@PROJECT_*@`, extensions (`mathjax`, `graphviz`, `extlinks`), `rst_prolog` commit substitutions.
- **Dependencies:** `sphinx_rtd_theme`, `recommonmark`, generated `git_version.py`.
- **Integration role:** Central doc build behavior/theme/linking configuration.
- **Risks:** Missing Python modules/extensions break doc build.
- **Study notes:** Includes a build-time workaround for git version insertion via generated module.

## `sources/input/libinput/doc/user/configuration.rst`
- **Purpose:** User-facing catalog of libinput configuration options.
- **Important symbols/config:** tapping, pointer accel, scrolling, click method, DWT/DWTP, calibration, rotation, tablet options.
- **Dependencies:** Caller exposure (compositor/X driver) rather than direct end-user libinput access.
- **Integration role:** Canonical option inventory tying feature docs to configurable knobs.
- **Risks:** Users may assume options exist universally; availability is device-dependent.
- **Study notes:** Repeated theme: libinput exposes APIs, caller controls UI/persistence.

## `sources/input/libinput/doc/user/contributing.rst`
- **Purpose:** End-to-end contributor workflow and project norms.
- **Important symbols/config:** pre-commit hooks, MR workflow, commit format (`Closes`, `Fixes`), CI troubleshooting.
- **Dependencies:** freedesktop GitLab process, build/test docs, coding style doc.
- **Integration role:** Onboarding + quality gate expectations for code/doc contributions.
- **Risks:** Spam/fork permission constraints can block newcomers.
- **Study notes:** Emphasizes linear “recipe” history and CI green status as review prerequisite.

## `sources/input/libinput/doc/user/dependencies.rst`
- **Purpose:** Template for distro package dependency commands.
- **Important symbols/config:** placeholders `@FEDORA_PACKAGES@`, etc.
- **Dependencies:** Generated from CI config via Meson/yq pipeline.
- **Integration role:** Included into build docs as machine-derived dependency list.
- **Risks:** If generation step fails, placeholders or stale values may persist.
- **Study notes:** Explicit warning notes it is autogenerated.

## `sources/input/libinput/doc/user/development.rst`
- **Purpose:** Developer index split between library users and libinput hackers.
- **Important symbols/config:** toctrees for behavior topics and internal docs.
- **Dependencies:** Linked pages (`absolute-axes`, `architecture`, `pointer-acceleration`, etc.).
- **Integration role:** Navigation hub for technical docs.
- **Risks:** Broken links/toctree drift if pages are renamed.
- **Study notes:** Keeps integration-facing and internals-facing material separate.

## `sources/input/libinput/doc/user/device-configuration-via-udev.rst`
- **Purpose:** Documents supported static udev properties and their effects.
- **Important symbols/config:** `LIBINPUT_CALIBRATION_MATRIX`, `LIBINPUT_IGNORE_DEVICE`, `ID_INPUT_*`, `MOUSE_DPI`, seat properties.
- **Dependencies:** udev/hwdb tooling (`udevadm`, `systemd-hwdb`) and device-quirks doc.
- **Integration role:** Contract between system device metadata and libinput initialization behavior.
- **Risks:** Wrong udev typing can misinitialize or hide devices.
- **Study notes:** Post-1.12 model-specific behavior moved to quirks, not hwdb.

## `sources/input/libinput/doc/user/device-quirks.rst`
- **Purpose:** Describes internal quirks database format, debugging, and available keys/matches.
- **Important symbols/config:** `Match*`, `Model*`, `Attr*`, local override file path.
- **Dependencies:** libinput quirks parser/tooling and udev metadata.
- **Integration role:** Mechanism for model-specific behavior corrections.
- **Risks:** Parser error disables all quirks; API marked unstable/no compatibility guarantees.
- **Study notes:** Local overrides are temporary; upstreaming is expected.

## `sources/input/libinput/doc/user/drag-3fg.rst`
- **Purpose:** Behavioral spec for three-finger drag interactions.
- **Important symbols/config:** gesture state transitions with/without tapping enabled.
- **Dependencies:** Touchpad gesture/tapping subsystems.
- **Integration role:** Clarifies expected button-hold semantics for callers/UI behavior.
- **Risks:** Implementation-defined nuances may change subtly over versions.
- **Study notes:** Core rule: finger-count transitions do not map directly to scrolling fallback mid-drag.

## `sources/input/libinput/doc/user/faqs.rst`
- **Purpose:** Consolidated answers for common support/configuration misconceptions.
- **Important symbols/config:** references to key topics (hwdb, quirks, configuration ownership, Wayland/X behavior).
- **Dependencies:** Many cross-doc anchors plus external blog/man links.
- **Integration role:** First-line support deflection and expectation setting.
- **Risks:** FAQ can become stale if behavior or policy changes.
- **Study notes:** Strong recurring message: many behaviors are caller/compositor responsibilities.

## `sources/input/libinput/doc/user/features.rst`
- **Purpose:** Feature index/toctree for libinput capabilities.
- **Important symbols/config:** links to debouncing, gestures, scrolling, tapping, tablets, switches, etc.
- **Dependencies:** Referenced feature pages.
- **Integration role:** Navigation entry point from top-level docs.
- **Risks:** Missing/new feature pages can desync the index.
- **Study notes:** Not a deep spec; primarily structure.

## `sources/input/libinput/doc/user/gestures.rst`
- **Purpose:** Gesture model and event semantics (pinch/swipe/hold) plus edge cases.
- **Important symbols/config:** gesture lifetime/cancel rules, hold states, touchscreen non-support rationale.
- **Dependencies:** Touchpad interaction subsystems (thumb/palm/tapping/software buttons).
- **Integration role:** Caller-facing contract for interpreting gesture event streams.
- **Risks:** Mis-handling `cancel` leads to broken UX; hold timing is intentionally implementation-defined.
- **Study notes:** Crucial: hold gestures are not a reliable replacement for tap detection logic.

## `sources/input/libinput/doc/user/git_version.py.in`
- **Purpose:** Tiny generated helper returning git revision strings for docs.
- **Important symbols/config:** `__GIT_VERSION__` placeholder, short vs full helpers.
- **Dependencies:** Meson `vcs_tag` generation step.
- **Integration role:** Feeds `conf.py` replacements (`|git_version|`, `|git_version_full|`).
- **Risks:** Fallback/unknown version if VCS metadata unavailable.
- **Study notes:** Pure build-time metadata glue.

## `sources/input/libinput/doc/user/ignoring-devices.rst`
- **Purpose:** Explains `LIBINPUT_IGNORE_DEVICE` semantics.
- **Important symbols/config:** property truthy vs exact `"0"` behavior; path vs udev context differences.
- **Dependencies:** udev rules and device-typing docs.
- **Integration role:** Targeted per-device exclusion without unsetting broader `ID_INPUT` roles.
- **Risks:** Overuse may mask real device classification issues.
- **Study notes:** Prefer unsetting `ID_INPUT*` if device should not be input at all.

## `sources/input/libinput/doc/user/incorrectly-enabled-hires.rst`
- **Purpose:** Diagnoses devices that advertise hi-res wheel axes but emit only low-res events.
- **Important symbols/config:** warning text, `REL_WHEEL_HI_RES`/`REL_HWHEEL_HI_RES`, quirk fix with `AttrEventCode`.
- **Dependencies:** `libinput record`, device-quirks mechanism.
- **Integration role:** Documents automatic fallback emulation and proper upstream fix path.
- **Risks:** Leaving bug unfixed keeps warning/noisy behavior and hides firmware/driver defects.
- **Study notes:** Detection is first low-res event without prior hi-res event; warning emitted once.

## `sources/input/libinput/doc/user/index.rst`
- **Purpose:** Top-level landing page and doc navigation root.
- **Important symbols/config:** hidden toctree, API link placeholder `@HTTP_DOC_LINK@/api/`, license excerpt.
- **Dependencies:** All major user-doc sections and generated build substitutions.
- **Integration role:** Primary entry page for users/developers.
- **Risks:** Incorrect link substitutions break API navigation.
- **Study notes:** Clarifies libinput as stack-level library, not app-level API for end-user apps.

## `sources/input/libinput/doc/user/lua-plugins.rst`
- **Purpose:** Full user/developer guide and API reference for Lua plugin system.
- **Important symbols/config:** load paths, registration/versioning, `libinput` global, `EvdevDevice`, frame mutation APIs.
- **Dependencies:** Lua 5.4 sandbox, compositor opting-in via `libinput_plugin_system_load_plugins()`.
- **Integration role:** Extension mechanism to alter evdev stream before core processing.
- **Risks:** Powerful but easy to misuse; can disable core features and create unstable behavior.
- **Study notes:** Plugin API is below libinput API; focus is evdev capabilities/frames, not high-level events.

## `sources/input/libinput/doc/user/meson.build`
- **Purpose:** Meson recipe for building user documentation artifacts.
- **Important symbols/config:** `sphinx-build` discovery, `yq` optional dependency extraction, `vcs_tag`, generated 404 pages, Sphinx custom target.
- **Dependencies:** Sphinx, Meson configure pipeline, `.gitlab-ci/config.yml` for package lists.
- **Integration role:** Transforms templates/assets into final HTML docs under `Documentation`.
- **Risks:** Missing tools (`sphinx-build` hard error, `yq` warning) change output completeness.
- **Study notes:** Contains explicit old-to-new URL mapping list used to auto-generate redirect pages.

## `sources/input/libinput/doc/user/middle-button-emulation.rst`
- **Purpose:** Describes left+right chord to middle-click behavior.
- **Important symbols/config:** `libinput_device_config_middle_emulation_set_enabled()`.
- **Dependencies:** Device button capabilities and clickpad button-mode interactions.
- **Integration role:** Defines policy and edge behavior where physical middle button is absent/ambiguous.
- **Risks:** Behavior is device-dependent, especially release timing and coexistence with software middle area.
- **Study notes:** Enabling may remove clickpad middle area semantics.

## `sources/input/libinput/doc/user/normalization-of-relative-motion.rst`
- **Purpose:** Explains DPI normalization model for relative motion.
- **Important symbols/config:** 1000dpi normalization threshold, `MOUSE_DPI` property format, touchpad axis scaling formula.
- **Dependencies:** udev/hwdb mouse metadata, pointer acceleration pipeline.
- **Integration role:** Baseline for consistent feel and for callers interpreting accelerated vs unaccelerated deltas.
- **Risks:** Missing/malformed DPI metadata yields incorrect feel.
- **Study notes:** Unaccelerated coordinates remain in device units; caller must interpret carefully.

## `sources/input/libinput/doc/user/palm-detection.rst`
- **Purpose:** Documents multi-strategy palm/thumb suppression and typing/trackpoint arbitration.
- **Important symbols/config:** pressure/size/tool/exclusion-zone methods, DWT/DWTP config APIs.
- **Dependencies:** Touchpad hardware signals, keyboard/trackpoint pairing, quirks.
- **Integration role:** Core accidental-input mitigation model.
- **Risks:** Hardware variability can cause false positives/negatives; pairing mistakes degrade DWT quality.
- **Study notes:** “Palm detection always enabled” except user-toggleable DWT subfeature.

## `sources/input/libinput/doc/user/pointer-acceleration.rst`
- **Purpose:** Developer-oriented description of acceleration math and profiles.
- **Important symbols/config:** profiles (`adaptive`, `flat`, `custom`), tracker-based velocity, factor bounds, custom curve sampling.
- **Dependencies:** Motion normalization and per-device behavior (mouse/touchpad/trackpoint/tablet).
- **Integration role:** Conceptual basis for filter implementation and configuration APIs.
- **Risks:** Custom profile misuse can produce non-intuitive/unstable control.
- **Study notes:** Distinguishes per-movement-type custom curves with fallback behavior.

## `sources/input/libinput/doc/user/reporting-bugs.rst`
- **Purpose:** Required data/process for actionable bug reports.
- **Important symbols/config:** reproducible sequence, `libinput-record`, config capture, device-specific checklists, issue tags.
- **Dependencies:** GitLab tracker, debug tools, udev/hwdb diagnostics.
- **Integration role:** Standardizes triage inputs to reduce maintainer load.
- **Risks:** Incomplete reports lead to stalled/closed issues (`waiting on reporter`, `cantfix`).
- **Study notes:** Strong policy around “fixed on master” vs distro packaging lag.

## `sources/input/libinput/doc/user/scrolling.rst`
- **Purpose:** Defines scrolling methods and behavior semantics.
- **Important symbols/config:** two-finger, edge, button scrolling; natural scrolling; source API deprecation note.
- **Dependencies:** Device capabilities, clickpad behavior, caller-side kinetic scrolling logic.
- **Integration role:** Caller contract for interpreting axis events and choosing method.
- **Risks:** Misconfiguration can disable expected actions (e.g., middle-button drag on trackpoints).
- **Study notes:** Horizontal scrolling is always generated; filtering belongs to caller.

## `sources/input/libinput/doc/user/seats.rst`
- **Purpose:** Explains physical vs logical seats and cross-device logical state.
- **Important symbols/config:** seat APIs and seat-level counts (`*_get_seat_*_count`).
- **Dependencies:** udev seat properties and runtime logical seat reassignment.
- **Integration role:** Governs multi-device interaction semantics (dragging/button state/touch slots).
- **Risks:** Wrong seat assignment breaks cross-device features (e.g., top buttons + trackpoint).
- **Study notes:** Logical seat change behaves like unplug/replug with state reset.

## `sources/input/libinput/doc/user/switches.rst`
- **Purpose:** Switch-event support and internal handling policy.
- **Important symbols/config:** lid/tablet-mode/keypad-slide mappings (`SW_*` to `LIBINPUT_SWITCH_*`).
- **Dependencies:** Kernel switch events and related device classes (touchpad/keyboard/trackpoint).
- **Integration role:** Automatic feature enable/disable based on hardware posture/state.
- **Risks:** Faulty switch state can disable devices unexpectedly; lid heuristics attempt mitigation.
- **Study notes:** Event ordering guarantee prevents duplicate consecutive same-state toggles.

## `sources/input/libinput/doc/user/t440-support.rst`
- **Purpose:** Specialized behavior for Lenovo *40 top software buttons.
- **Important symbols/config:** `INPUT_PROP_TOPBUTTONPAD`, top-zone geometry, event rerouting to trackpoint device.
- **Dependencies:** Kernel fixes for early firmware bugs; seat relation with trackpoint.
- **Integration role:** Documents nonstandard clickpad+trackpoint integration path.
- **Risks:** Buggy firmware/range data requires kernel-level fixes for correctness.
- **Study notes:** Top buttons can remain usable while touchpad pointer is disabled.

## `sources/input/libinput/doc/user/tablet-debugging.rst`
- **Purpose:** Quick diagnostics for tablet device rejection.
- **Important symbols/config:** required capabilities (`ABS_X/Y`, `BTN_TOOL_PEN`/`BTN_STYLUS`, axis resolution).
- **Dependencies:** Kernel/HID correctness, hwdb overrides via systemd where needed.
- **Integration role:** Triage guide for deciding whether issue belongs to udev, kernel, or hwdb.
- **Risks:** Mislabelled `ID_INPUT_TABLET` causes false tablet classification and ignored devices.
- **Study notes:** `libinput record` is the primary verification tool before filing upstream bugs.

