# Research: sources/desktop/mutter/src/tests/monitor-configs/non-preferred-tiled-custom-resolution.xml

Source group: `group-011677-bd28dc68aa69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `detached-groups.xml`
- **Purpose:** Fixture for layouts with two spatially separated monitor groups.
- **Key config/symbols:** 8 logical monitors, `layoutmode=logical`, one group at `x≈0`, another at `x≈10000`; repeated `DP-1/DP-2` monitor specs.
- **Dependencies/integration role:** Parsed by monitor-config tests validating logical layout graph handling for disconnected regions.
- **Risks/study notes:** Duplicate monitor identities across multiple logical monitors are intentionally odd; good for testing parser/validator robustness and group-detachment behavior.

### `first-rotated.xml`
- **Purpose:** Validates rotation handling when the first/primary monitor is rotated.
- **Key config/symbols:** First logical monitor has `<rotation>right</rotation>`; second is normal at `x=768` (rotated width offset).
- **Dependencies/integration role:** Exercises transform math in logical coordinate placement.
- **Risks/study notes:** Rotation affects effective geometry; regressions typically show as wrong offsets or overlap.

### `forlease-invalid.xml`
- **Purpose:** Negative test for monitor leasing rules.
- **Key config/symbols:** Active `DP-1` is also listed under `<forlease>`.
- **Dependencies/integration role:** Tests parser/validator enforcing “leased monitors must not be active in logical monitors.”
- **Risks/study notes:** Must fail or warn deterministically; otherwise lease API safety is weakened.

### `forlease.xml`
- **Purpose:** Positive leasing fixture.
- **Key config/symbols:** `DP-1` active; `DP-2` listed in both `<disabled>` and `<forlease>`.
- **Dependencies/integration role:** Matches D-Bus “monitors-for-lease” semantics in persisted XML.
- **Risks/study notes:** Disabled and leased sets must stay consistent; mismerge can accidentally enable leased outputs.

### `fractional-scale.xml`
- **Purpose:** Baseline fractional scaling fixture.
- **Key config/symbols:** Single primary logical monitor with `<scale>1.5</scale>`, mode `1200x900`.
- **Dependencies/integration role:** Tests non-integer scale parsing/storage.
- **Risks/study notes:** Rounding drift can break coordinate stability across reloads.

### `full-hd-fractional-scale-1.25.xml`
- **Purpose:** Fractional scale precision test at 1080p.
- **Key config/symbols:** Virtual monitor `Meta-0`, `1920x1080`, `<scale>1.25</scale>`.
- **Dependencies/integration role:** Used in scale pipeline tests with virtual backends.
- **Risks/study notes:** 1.25 often reveals fractional-to-integer conversion edge cases.

### `full-hd-fractional-scale-1.5.xml`
- **Purpose:** Alternate 1080p fractional scale fixture.
- **Key config/symbols:** Same as above but `<scale>1.5</scale>`.
- **Dependencies/integration role:** Compares behavior across common fractional factors.
- **Risks/study notes:** Larger scale can expose different rounding and cursor mapping behavior.

### `high-precision-fractional-scale.xml`
- **Purpose:** Stress test for high-precision floating-point scale parsing.
- **Key config/symbols:** `<scale>1.3763440847396851</scale>`.
- **Dependencies/integration role:** Exercises serializer/parser precision and persistence fidelity.
- **Risks/study notes:** Precision loss can cause flaky equality checks and config churn.

### `interlaced.xml`
- **Purpose:** Tests mode flags persistence.
- **Key config/symbols:** `<flag>interlace</flag>` inside mode.
- **Dependencies/integration role:** Verifies mode flag mapping from XML to backend mode selection.
- **Risks/study notes:** If flag handling regresses, wrong mode can be applied despite matching width/height/rate.

### `kms-cursor-hotplug-off.xml`
- **Purpose:** Cursor behavior fixture for hotplug-off scenario.
- **Key config/symbols:** Active tiny virtual `Meta-0` (`100x100`), `Virtual-1` listed under `<disabled>`.
- **Dependencies/integration role:** KMS test path for cursor constraints when an output is disabled/disconnected.
- **Risks/study notes:** Cursor bounds/state migration bugs often appear during enable/disable transitions.

### `kms-cursor-hotplug-on.xml`
- **Purpose:** Cursor behavior fixture for hotplug-on scenario.
- **Key config/symbols:** Active `Virtual-1` plus second active `Meta-0` at `x=1024`.
- **Dependencies/integration role:** Tests cursor handling across newly active multi-monitor layouts.
- **Risks/study notes:** Mixed monitor sizes and activation order can trigger pointer warping/regression.

### `kms-cursor-scale.xml`
- **Purpose:** Cursor mapping test with scaling.
- **Key config/symbols:** First monitor has `<scale>2</scale>` and second monitor begins at `x=512`.
- **Dependencies/integration role:** Verifies logical coordinate conversion under HiDPI scaling in KMS tests.
- **Risks/study notes:** Incorrect scaled origin causes discontinuities at monitor boundary.

### `lid-scale.xml`
- **Purpose:** Internal panel scale fixture for laptop lid scenarios.
- **Key config/symbols:** `eDP-1`, `1920x1080`, `<scale>2</scale>`.
- **Dependencies/integration role:** Used where panel identity (internal display) matters for policy decisions.
- **Risks/study notes:** Internal-panel heuristics + scale restoration are common regression points.

### `lid-switch.xml`
- **Purpose:** Multi-state fixture for lid open/close and external monitor transitions.
- **Key config/symbols:** Three `<configuration>` blocks mixing `eDP-1` and `DP-1` with rotations (`right`/`left`).
- **Dependencies/integration role:** Tests config matching/selection across hardware state changes.
- **Risks/study notes:** Wrong configuration match can flip orientation or choose stale primary unexpectedly.

### `max-bpc.xml`
- **Purpose:** Tests persistence of color depth constraint.
- **Key config/symbols:** `<maxbpc>12</maxbpc>` under monitor.
- **Dependencies/integration role:** Hooks into connector property application path.
- **Risks/study notes:** Unsupported property handling must degrade safely without breaking mode set.

### `mirrored.xml`
- **Purpose:** Mirror-mode fixture.
- **Key config/symbols:** One logical monitor contains two `<monitor>` entries (`DP-1`, `DP-2`) with same mode.
- **Dependencies/integration role:** Validates clone/mirror grouping semantics.
- **Risks/study notes:** Backend must ensure compatibility across mirrored outputs; mismatches should be rejected cleanly.

### `non-preferred-tiled-custom-resolution.xml`
- **Purpose:** Tests acceptance of custom/non-preferred mode on tiled-related path.
- **Key config/symbols:** `DP-2` set to `800x600@60`.
- **Dependencies/integration role:** Exercises mode selection logic when chosen mode is not default/preferred.
- **Risks/study notes:** Can regress into forced preferred mode or validation failures.

### `oneoff.xml`
- **Purpose:** Baseline fixture with one active and one disabled monitor.
- **Key config/symbols:** Active `DP-1`, disabled `DP-2`, explicit `<scale>1</scale>`.
- **Dependencies/integration role:** Covers disabled-output persistence without leasing.
- **Risks/study notes:** Disabled list ordering/identity matching is easy to break in migrations.

### `pointer-constraint.xml`
- **Purpose:** Tests pointer confinement across configuration changes.
- **Key config/symbols:** Two configurations: first single `100x100`; second L-shaped two-monitor layout (`Meta-0` + `Meta-1`).
- **Dependencies/integration role:** Used by tests ensuring pointer remains in valid logical space after reconfiguration.
- **Risks/study notes:** Boundary math bugs can strand pointer in invalid region.

### `policy-dbus-invalid.xml`
- **Purpose:** Negative policy parsing fixture.
- **Key config/symbols:** Two `<dbus>` entries (`no` then `yes`) under one `<policy>`.
- **Dependencies/integration role:** Validates duplicate-policy-element handling.
- **Risks/study notes:** Must warn and choose deterministic fallback; ambiguity can open/close D-Bus config unexpectedly.

### `policy-dbus.xml`
- **Purpose:** Valid policy fixture to disable ApplyMonitorsConfig via D-Bus.
- **Key config/symbols:** `<policy><dbus>no</dbus></policy>`.
- **Dependencies/integration role:** Parsed by monitor-config store policy tests.
- **Risks/study notes:** Policy scope (system/user precedence) should be verified in integration tests.

### `policy-duplicate.xml`
- **Purpose:** Negative fixture for duplicate store entries.
- **Key config/symbols:** `<stores><store>user</store><store>user</store></stores>`.
- **Dependencies/integration role:** Exercises de-dup/validation in policy parser.
- **Risks/study notes:** Silent acceptance can hide misconfiguration and make load order unclear.

### `policy-empty.xml`
- **Purpose:** Negative fixture for empty store value.
- **Key config/symbols:** `<store></store>`.
- **Dependencies/integration role:** Validates enum/token checks for policy stores.
- **Risks/study notes:** Empty token should not be coerced; coercion creates non-obvious behavior.

### `policy-invalid.xml`
- **Purpose:** Negative fixture for unknown store token.
- **Key config/symbols:** `user` plus `not-a-store`.
- **Dependencies/integration role:** Tests invalid-value handling and warning path.
- **Risks/study notes:** Parser should reject unknown values without corrupting valid entries.

### `policy-multiple.xml`
- **Purpose:** Negative/edge fixture for multiple `<stores>` blocks.
- **Key config/symbols:** Two `<stores>` sections with reversed order.
- **Dependencies/integration role:** Ensures schema rules about singular policy blocks are enforced.
- **Risks/study notes:** If multiple blocks are merged unpredictably, config source precedence becomes unstable.

### `policy.xml`
- **Purpose:** Valid policy + configuration combined.
- **Key config/symbols:** `<store>system</store>` and one valid logical monitor configuration.
- **Dependencies/integration role:** End-to-end check that policy and layout can coexist in one file.
- **Risks/study notes:** Useful baseline for precedence testing between system and user stores.

### `primary.xml`
- **Purpose:** Primary monitor selection fixture.
- **Key config/symbols:** Two logical monitors; first explicitly `primary=no`, second `primary=yes`.
- **Dependencies/integration role:** Tests primary assignment independent of monitor order.
- **Risks/study notes:** Regressions often default primary to first entry, ignoring explicit flag.

### `refresh-rate-mode-fixed.xml`
- **Purpose:** Tests variable/fixed refresh mode metadata parsing.
- **Key config/symbols:** `<ratemode>fixed</ratemode>` in mode.
- **Dependencies/integration role:** Maps XML mode preference to VRR/static refresh policy.
- **Risks/study notes:** Unsupported ratemode should fail gracefully, not silently flip semantics.

### `refresh-rate-mode-variable.xml`
- **Purpose:** VRR-oriented counterpart fixture.
- **Key config/symbols:** `<ratemode>variable</ratemode>`.
- **Dependencies/integration role:** Exercises variable refresh preference in config pipeline.
- **Risks/study notes:** Backend capability mismatch should be reported clearly.

### `rgb-range.xml`
- **Purpose:** Tests RGB range connector property persistence.
- **Key config/symbols:** `<rgbrange>limited</rgbrange>`.
- **Dependencies/integration role:** Connects monitor config to KMS “Broadcast RGB” style property handling.
- **Risks/study notes:** Property may be unsupported per connector; fallback behavior matters.

### `scale.xml`
- **Purpose:** Integer HiDPI scale baseline.
- **Key config/symbols:** Single monitor, `<scale>2</scale>`, `1920x1080`.
- **Dependencies/integration role:** Canonical scale fixture for parser and geometry tests.
- **Risks/study notes:** Serves as control when diagnosing fractional-scale regressions.

### `second-rotated-tiled.xml`
- **Purpose:** Rotation + non-native/tiled-like mode combination fixture.
- **Key config/symbols:** Second monitor rotated left with `800x600`; first at `y=256`.
- **Dependencies/integration role:** Tests transform math with asymmetric monitor dimensions.
- **Risks/study notes:** Offset calculations can drift when rotation and non-matching heights combine.

### `second-rotated.xml`
- **Purpose:** Rotation fixture where second monitor is rotated with equal nominal mode size.
- **Key config/symbols:** Second monitor `rotation=left`, both modes `1024x768`, first at `y=256`.
- **Dependencies/integration role:** Similar to previous but removes custom-resolution variable.
- **Risks/study notes:** Good A/B against tiled variant to isolate rotation-only issues.

### `single.xml`
- **Purpose:** Simplest valid single-monitor configuration.
- **Key config/symbols:** One primary `DP-1` at `1920x1080`.
- **Dependencies/integration role:** Smoke fixture for baseline parser/config application.
- **Risks/study notes:** Often used as control case; failures here indicate broad parser regressions.

### `stable-rounding.xml`
- **Purpose:** Verifies stable coordinate/mode rounding under fractional scale.
- **Key config/symbols:** Virtual monitor `960x720` with `<scale>1.5</scale>`.
- **Dependencies/integration role:** Targets deterministic serialization and repeat-apply stability.
- **Risks/study notes:** Non-stable rounding causes config rewrite loops and test flakiness.

### `switch-remember-scale.xml`
- **Purpose:** Tests scale retention when switching between internal/external outputs.
- **Key config/symbols:** `eDP-1` and `DP-1` both at `<scale>2</scale>`, second monitor at `x=960`.
- **Dependencies/integration role:** Exercises per-monitor remembered scale state across topology changes.
- **Risks/study notes:** Common bug: scale remembered globally, not per monitor identity.

### `tiled-custom-resolution.xml`
- **Purpose:** Tiled-monitor path with custom resolution and scale.
- **Key config/symbols:** `DP-1`, mode `640x480`, `<scale>2</scale>`.
- **Dependencies/integration role:** Tests non-default mode acceptance in tiled-related logic.
- **Risks/study notes:** Extreme small modes can expose integer division/clamping bugs.

### `tiled.xml`
- **Purpose:** Baseline tiled-related fixture.
- **Key config/symbols:** `DP-1`, `800x600`, `<scale>2</scale>`.
- **Dependencies/integration role:** Control case for tiled/custom-resolution comparisons.
- **Risks/study notes:** Helps isolate whether failures are due to tiling path or custom mode choice.

### `underscanning.xml`
- **Purpose:** Tests underscan property persistence.
- **Key config/symbols:** `<underscanning>yes</underscanning>` under monitor.
- **Dependencies/integration role:** Validates connector property parsing/application.
- **Risks/study notes:** Unsupported underscan should not break overall mode apply.

### `unknown-elements.xml`
- **Purpose:** Forward-compatibility fixture for unknown XML nodes.
- **Key config/symbols:** Unknown elements at root, configuration, and logicalmonitor levels.
- **Dependencies/integration role:** Ensures parser ignores unrecognized tags while preserving known config.
- **Risks/study notes:** Strict parsers may reject future schema extensions; this guards against that regression.

### `vertical.xml`
- **Purpose:** Vertical stacking topology fixture.
- **Key config/symbols:** Second monitor at `x=0, y=768`; differing resolutions (`1024x768` + `800x600`).
- **Dependencies/integration role:** Tests vertical adjacency and logical workspace dimensions.
- **Risks/study notes:** Boundary/cursor transitions can fail when heights differ.

### `vkms-640x480.xml`
- **Purpose:** VKMS-specific small-mode baseline.
- **Key config/symbols:** `Virtual-1`, `640x480@59.94`, `<scale>1</scale>`.
- **Dependencies/integration role:** Used in virtual kernel mode-setting test environments.
- **Risks/study notes:** Fractional refresh (`59.94`) is useful for rate parsing/precision checks.

