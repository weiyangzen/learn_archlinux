# Research: sources/desktop/mutter/src/tests/migration/horizontal-strip-finished.xml

Source group: `group-011676-c780444acc49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/migration/horizontal-strip-finished.xml`
- **Purpose:** Expected post-migration monitor config fixture for a “horizontal strip” topology.
- **Important symbols/config:** Two `<configuration>` blocks are present, explicitly split by `<layoutmode>` values `logical` and `physical`. Four `<logicalmonitor>` entries map DP-1..DP-4 with mixed scales (`1`/`2`), fixed mode `800x600@60`, and primary on DP-3.
- **Dependencies:** Consumed by Mutter monitor-configuration migration tests that parse XML schema version `2` and validate transformed output.
- **Integration role:** Acts as the “golden” result to compare against migration output from the non-finished input fixture.
- **Risks:** Coordinate correctness is sensitive; small x/y mistakes or wrong primary flag would cause regression noise. Mixed scale monitors increase chance of logical-vs-physical placement bugs.
- **Study notes:** Compare this directly with `horizontal-strip.xml` to isolate migration-added structure (`layoutmode` split) versus unchanged monitor identity/mode data.

### `sources/desktop/mutter/src/tests/migration/horizontal-strip.xml`
- **Purpose:** Pre-migration input fixture for the same horizontal-strip layout.
- **Important symbols/config:** Single `<configuration>` only; no `<layoutmode>` field. Four logical monitors (DP-1..DP-4), same mode/rate and scale mix as finished variant, primary on DP-3.
- **Dependencies:** Parsed by migration test harness as legacy/older-form config input.
- **Integration role:** Source fixture fed into migration logic; output should match `horizontal-strip-finished.xml`.
- **Risks:** If parser semantics for missing `layoutmode` change, migration baseline can drift. Coordinates already include non-trivial offsets (`y=550`, `y=900`), so arithmetic assumptions matter.
- **Study notes:** This fixture is useful for verifying default-mode inference and duplication into both logical/physical configs during migration.

### `sources/desktop/mutter/src/tests/migration/rotated-finished.xml`
- **Purpose:** Expected post-migration fixture for a rotated-monitor arrangement.
- **Important symbols/config:** Two `<configuration>` blocks (`logical`, `physical`). DP-1 is primary and has `<transform><rotation>right</rotation><flipped>no</flipped></transform>`. Three monitors at `1920x1080@60`; scales `1`, `2`, `1`.
- **Dependencies:** Used by migration tests validating transform preservation plus layoutmode expansion.
- **Integration role:** Golden output paired with `rotated.xml`, ensuring migration keeps rotation/flip metadata intact while normalizing configuration structure.
- **Risks:** Rotation changes effective geometry expectations; migration bugs may appear as coordinate mismatches even when raw mode values are unchanged.
- **Study notes:** Key assertion area is transform fidelity across both generated layout modes, not just monitor presence.

### `sources/desktop/mutter/src/tests/migration/rotated.xml`
- **Purpose:** Pre-migration input fixture for rotated topology.
- **Important symbols/config:** Single `<configuration>` without `layoutmode`; includes DP-1 rotation-right transform and primary flag; three monitors with shared mode `1920x1080@60`.
- **Dependencies:** Input to XML migration path under Mutter test suite.
- **Integration role:** Baseline legacy structure expected to migrate into `rotated-finished.xml`.
- **Risks:** Any migration step that drops or rewrites `<transform>` fields would silently break orientation behavior.
- **Study notes:** This is a good minimal case for testing that rotation metadata survives migration while config-level structure changes.

