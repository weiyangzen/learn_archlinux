# Research: sources/input/libxkbcommon/data/enums/xkbcommon-features.yaml

Source group: `group-022726-ee77c236fb4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/data/enums/xkbcommon-compose.yaml`

- **Purpose**: Declares compose-related enum sets extracted from `xkbcommon-compose.h` for data-driven consumption (likely codegen, bindings, validation, docs).
- **Important symbols/config**:
  - `xkb_compose_format`: only `XKB_COMPOSE_FORMAT_TEXT_V1=1` is present.
  - `xkb_compose_status`: full compose state machine outcomes (`NOTHING`, `COMPOSING`, `COMPOSED`, `CANCELLED`).
  - `xkb_compose_feed_result`: input acceptance contract (`IGNORED` vs `ACCEPTED`).
  - `*_NO_FLAGS=0` placeholders indicate flag-style APIs with currently minimal options.
- **Dependencies**: Conceptually tied to compose APIs and to feature registry entries in `xkbcommon-features.yaml` (`...COMPOSE_FORMAT`, `...COMPOSE_STATUS`, etc.).
- **Integration role**: Canonical numeric mapping for compose constants; critical for ABI-stable interop across language bindings and serialized metadata.
- **Risks**:
  - Enum drift if upstream header adds new compose formats/flags/statuses.
  - Consumers may incorrectly treat status/feed results as interchangeable booleans instead of distinct states.
- **Study notes**: Verify downstream handling of `CANCELLED` path and whether unknown future enum values are safely tolerated.

## FILE: `sources/input/libxkbcommon/data/enums/xkbcommon-errors.yaml`

- **Purpose**: Defines `xkb_error_code` numeric contract from `xkbcommon-errors.h`.
- **Important symbols/config**:
  - `XKB_SUCCESS=0`, `XKB_ERROR_INVALID=-1`.
  - Domain-specific errors tied to unsupported enum/config choices and ABI checks (`UNSUPPORTED_*`, `ABI_*`).
  - Non-contiguous positive codes suggest reserved/error-space organization rather than dense indexing.
- **Dependencies**: Linked semantically to enum families in `xkbcommon.yaml` and feature IDs in `xkbcommon-features.yaml` (many errors reference unsupported enum policies/modes/flags).
- **Integration role**: Central error normalization layer for API results, logging, and compatibility gates.
- **Risks**:
  - Treating nonzero as generic failure loses diagnostic precision.
  - Hardcoding assumptions about contiguous ranges can break parsers/UI mappings.
- **Study notes**: Check whether caller code preserves raw numeric codes and maps them to actionable remediation paths.

## FILE: `sources/input/libxkbcommon/data/enums/xkbcommon-features.yaml`

- **Purpose**: Feature-ID registry (`xkb_feature`) that appears to version/capability-tag enum families.
- **Important symbols/config**:
  - IDs grouped by subsystem bands (e.g., base enums, keymap/state/events, compose around `30000+`).
  - Entries directly name enum groups from other YAML files (e.g., `...ENUM_KEYMAP_FORMAT`, `...ENUM_COMPOSE_STATUS`).
- **Dependencies**: Depends on existence and stability of enum groups in `xkbcommon.yaml`, `xkbcommon-compose.yaml`, and `xkbcommon-errors.yaml`.
- **Integration role**: Capability negotiation/introspection anchor so consumers can reason about which enum families are supported.
- **Risks**:
  - Adding enums without corresponding feature IDs (or vice versa) creates mismatch in compatibility signaling.
  - Consumers may incorrectly interpret numeric spacing as strict hierarchy/order.
- **Study notes**: Validate one-to-one coverage between declared `XKB_FEATURE_ENUM_*` entries and actual enum group datasets.

## FILE: `sources/input/libxkbcommon/data/enums/xkbcommon.yaml`

- **Purpose**: Core xkbcommon enum catalog from `xkbcommon.h`; largest shared constant surface.
- **Important symbols/config**:
  - Many bitmask flag sets (`context`, `serialize`, `iterator`, `state_component`, `keyboard_control`, `a11y`).
  - Key state/event modeling split across:
    - `xkb_event_type` (`KEY_DOWN/REPEATED/UP`, `COMPONENTS_CHANGE`)
    - `xkb_key_direction` (`UP/DOWN/REPEATED`)
  - Policy/mode enums: `layout_out_of_range_policy`, `state_mode`, `consumed_mode`.
  - Matching semantics: `xkb_state_match` mixes low-bit modes with high-bit modifier `NON_EXCLUSIVE=65536`.
- **Dependencies**: Baseline for features registry (`xkbcommon-features.yaml`) and for error meanings (`xkbcommon-errors.yaml` unsupported-* codes).
- **Integration role**: Primary ABI contract for keymap compilation, state tracking, event processing, accessibility controls, and serialization behavior.
- **Risks**:
  - Bitmask misuse (especially mixed semantic sets) can cause subtle state bugs.
  - Overlap between `event_type` and `key_direction` can be mis-modeled in wrappers.
  - Future enum additions may break exhaustive `switch` logic in strict languages.
- **Study notes**: Audit consumers for correct bitwise handling, exhaustive default branches, and explicit treatment of strict compile/serialize flags.

