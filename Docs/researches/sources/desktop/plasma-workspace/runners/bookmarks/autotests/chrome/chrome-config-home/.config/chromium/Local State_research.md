# Research: sources/desktop/plasma-workspace/runners/bookmarks/autotests/chrome/chrome-config-home/.config/chromium/Local State

Source group: `group-013113-c7e329f4029a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/runners/bookmarks/autotests/chrome/chrome-config-home/.config/chromium/Local State`

- **Purpose**: Chromium-wide `Local State` JSON fixture for bookmark runner autotests. It represents browser-global metadata (not per-profile bookmark content) and helps tests run against a realistic Chrome/Chromium home layout.
- **Important symbols/configuration**:
  - `profile.info_cache`: defines two profiles, `Default` and `Profile 1` (`name: "First user"` / `"Awesome"`), with avatar/theme metadata.
  - `profile.last_used: "Default"` and `profiles_created: 2`: establishes default-profile selection and multi-profile presence.
  - `local_state.multiple_profile_prefs_version: 7`: profile prefs schema/version marker.
  - `ntp.*` and `show-first-run-bubble: false`: suppresses first-run/new-tab onboarding behavior in this fixture state.
  - `user_experience_metrics.stability.exited_cleanly: true` plus launch/crash counters: indicates a clean previous session snapshot.
  - `shutdown.*` and `was.restarted: false`: prior shutdown/restart status.
- **Dependencies**:
  - Consumed by Chromium-compatible profile discovery logic in tests.
  - Coupled to sibling test fixture directories/files under `.config/chromium` (especially profile directories like `Default`/`Profile 1`).
  - JSON key names depend on Chromium’s expected local-state schema.
- **Integration role**:
  - Provides deterministic environment signals for code that enumerates browser profiles before locating bookmark stores.
  - Multi-profile entries are likely important for validating profile selection/fallback behavior in the bookmarks runner tests.
- **Risks**:
  - **Schema drift**: hardcoded legacy fields/versions (e.g., old `stats_version`) may age out relative to parser expectations.
  - **Test brittleness**: tests may accidentally rely on incidental telemetry/shutdown counters instead of only required profile keys.
  - **Locale assumptions**: `promo_locale: "en-US"` can mask locale-sensitive behavior if test logic unintentionally reads it.
- **Study notes**:
  - Treat `Local State` as global profile index/state; actual bookmarks are usually in per-profile files.
  - For future fixture minimization, verify which keys are truly required by the runner and trim nonessential telemetry fields to reduce maintenance.

