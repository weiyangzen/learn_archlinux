# Research: sources/desktop/kscreen/tests/configs/steamdeckAndExternal.json

Source group: `group-010880-ec51f77aef61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kscreen/tests/configs/laptopAndExternal.json`
- **Purpose:** Two-output baseline fixture (internal laptop panel + external HDMI) for non-rotated OSD action behavior.
- **Important symbols/configuration:**  
  `screen.maxActiveOutputsCount=2`; internal `LVDS1` is `enabled=true`, `primary=true`, `currentModeId=3` (`1280x800`), `rotation=1`; external `HDMI1` is `connected=true` but `enabled=false`, has preferred `1920x1080` (`id=4`), positioned at `x=1280`.
- **Dependencies:** Loaded by [`osdactions.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/tests/osdactions.cpp:94) via Fake backend; parsed by [`parser.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/libkscreen/backends/fake/parser.cpp:98) (`type`, modes, preferred modes, rotation, etc.).
- **Integration role:** Drives `SwitchToExternal`, `SwitchToInternal`, `Clone`, `ExtendLeft`, `ExtendRight` tests (non-rotated path). Shared modes between outputs allow clone-mode selection.
- **Risks:**  
  Enum coupling (`rotation=1` assumed “None”); `type` relies on string matching heuristics in parser; fixture uses numeric mode IDs while runtime APIs treat IDs as strings (works today via QVariant conversion, but easy to regress).
- **Study notes:** This is the “legacy-style” schema (string `type`, fewer optional fields), useful as control against newer/hybrid fixtures.

## FILE: `sources/desktop/kscreen/tests/configs/steamdeckAndExternal.json`
- **Purpose:** Rotated internal-display scenario (Steam Deck-like panel) plus external HDMI, used to validate rotated OSD actions and clone failure path.
- **Important symbols/configuration:**  
  Internal output `eDP` (`id=82`) has one mode (`800x1280` logical mode entry), `currentModeId="85"`, `rotation=8` (right rotation), `type=7` (panel enum-style), `enabled=true`; external `HDMI1` starts `enabled=false`. Includes extra fields (`followPreferredMode`, `priority`, `replicationSource`, `sizeMM`, `scale`).
- **Dependencies:** Loaded by rotated tests in [`osdactions.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/kscreen/tests/osdactions.cpp:174); interpreted by Fake parser in [`parser.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/libkscreen/backends/fake/parser.cpp:127).
- **Integration role:** Covers `SwitchTo*`, `Extend*`, and `Clone` under rotation. `Clone` is expected to return `nullptr` because no common mode sizes exist between internal/external mode sets.
- **Risks:**  
  Mixed schema in one file (string + numeric `type`, string mode IDs + numeric IDs on HDMI) can mask parser strictness regressions. Parser is permissive for unknown keys, so fixture may silently drift from production serialization contracts.
- **Study notes:** Good stress fixture for compatibility layers: verifies panel detection from numeric `type=7` and rotation-preservation logic in OSD action flow.

