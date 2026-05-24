# Research: sources/gaming/gamescope/scripts/00-gamescope/displays/deckhd.steamdeck.deckhd-lcd.lua

Source group: `group-017865-f62e9642e618`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/gamescope/scripts/00-gamescope/displays/asus.rogally.lcd.lua`
- **Purpose**: Registers ASUS ROG Ally / Ally X LCD profile in `gamescope.config.known_displays` with VRR-oriented dynamic mode generation.
- **Key symbols/config**: `rogally_lcd_refresh_rates` (`48..120`), HDR fallback block (`supported=false`), `dynamic_modegen` using a precomputed `vfps` table and `gamescope.modegen.adjust_front_porch`.
- **Dependencies**: `gamescope.config`, `gamescope.modegen` (`adjust_front_porch`, `calc_vrefresh`), `gamescope.eotf.gamma22`, logging helpers `debug/warn`, helper `zero_index`.
- **Integration role**: `matches(display)` checks vendor/product plus either `model` or `data_string` for two panel variants; returns priority `5000`.
- **Risks**: Hard-coded `vfps` mapping must stay aligned with refresh list and `zero_index` behavior; out-of-range refresh silently falls back to `base_mode`.
- **Study notes**: Good example of fixed-clock + variable VFP strategy for low-latency VRR panels.

### `sources/gaming/gamescope/scripts/00-gamescope/displays/deckhd.steamdeck.deckhd-lcd.lua`
- **Purpose**: Adds support for unofficial DeckHD replacement panel on Steam Deck.
- **Key symbols/config**: Refresh range `40..60`; HDR marked unsupported; `dynamic_modegen` enforces `1200x1920` with fixed H/V timings then computes max clock per target refresh.
- **Dependencies**: `gamescope.modegen` (`set_resolution`, `set_h_timings`, `set_v_timings`, `calc_max_clock`, `calc_vrefresh`), `gamescope.eotf`.
- **Integration role**: Exact EDID match `vendor=DHD`, `model=DeckHD-1200p`, `product=0x4001`, priority `5000`.
- **Risks**: Comment notes missing/unknown colorimetry; mode tuning is resolution-specific and may not generalize.
- **Study notes**: Simple “LCD Deck-style” modegen template with static porch/sync values.

### `sources/gaming/gamescope/scripts/00-gamescope/displays/gpd.win4.lcd.lua`
- **Purpose**: Registers GPD Win 4 LCD with custom colorimetry and broad low-refresh support (`31..60`).
- **Key symbols/config**: `gpd_win4_lcd_colorimetry` from EDID; fixed `1920x1080` timings in `dynamic_modegen`; HDR unsupported fallback values.
- **Dependencies**: `gamescope.modegen` timing/clock helpers, `gamescope.eotf.gamma22`, `debug`.
- **Integration role**: Matches `vendor/model` from `lcd_types` list (currently one entry), returns `5000`.
- **Risks**: No product-id check may increase false-positive risk if same model string appears elsewhere.
- **Study notes**: Demonstrates explicit colorimetry attachment to display profile.

### `sources/gaming/gamescope/scripts/00-gamescope/displays/lenovo.legiongo.lcd.lua`
- **Purpose**: Profile for Lenovo Legion Go LCD with two supported refresh points.
- **Key symbols/config**: `dynamic_refresh_rates = {60, 144}`; HDR unsupported; modegen fixed at `1600x2560` with hard-coded timings.
- **Dependencies**: Same core `gamescope.modegen` timing/clock APIs and `gamescope.eotf`.
- **Integration role**: Strict match on `vendor=LEN`, `model="Go Display"`, `product=0x0001`, priority `5000`.
- **Risks**: Sparse refresh list limits granularity; comments question EDID colorimetry validity.
- **Study notes**: Minimal, strict-ID profile likely intended for a single known panel SKU.

### `sources/gaming/gamescope/scripts/00-gamescope/displays/lenovo.legiongos.lcd.lua`
- **Purpose**: Supports Lenovo Legion Go S LCD with non-contiguous refresh set around ~60 and ~120 bands.
- **Key symbols/config**: `legiongos_lcd_refresh_rates`; HDR unsupported; `dynamic_modegen` uses fixed `1920x1200` timings and clock scaling (not VFP tuning).
- **Dependencies**: `gamescope.modegen` resolution/timing/clock methods, `gamescope.eotf`.
- **Integration role**: Matches one of three explicit `(vendor, model, product)` tuples; returns `5000`.
- **Risks**: Refresh list has gaps by design; unsupported rates fall outside profile behavior. Reliance on exact EDID triplets can miss firmware/ID variants.
- **Study notes**: Contrasts with VRR/VFP approach; comments explain panel not responsive to VFP tuning.

### `sources/gaming/gamescope/scripts/00-gamescope/displays/onexplayer.f1.oled.lua`
- **Purpose**: Registers OneXPlayer F1 OLED panel (`YHB02P25`) with HDR enabled.
- **Key symbols/config**: OLED colorimetry table; refresh rates `{120, 144}`; HDR `supported=true`, `force_enabled=true`, peak values specified.
- **Dependencies**: `gamescope.modegen` APIs for 1080x1920 timings/clock, `gamescope.eotf.gamma22`.
- **Integration role**: Match rule on `vendor=YHB` and `model=YHB02P25`, priority `5000`.
- **Risks**: No product-id constraint; only two refresh targets may not cover all panel firmware modes.
- **Study notes**: Very similar timing/colorimetry pattern to `zotac.zone.oled.lua`, suggesting shared/similar panel characteristics.

### `sources/gaming/gamescope/scripts/00-gamescope/displays/valve.steamdeck.lcd.lua`
- **Purpose**: Main Steam Deck LCD profile with dynamic 40–60Hz support and measured colorimetry.
- **Key symbols/config**: Two colorimetry tables (`spec` vs `measured`, measured active); HDR unsupported fallback; fixed `800x1280` timing set with clock-per-refresh modegen.
- **Dependencies**: `gamescope.modegen` full timing/clock pipeline, `gamescope.eotf`, Lua iteration helpers.
- **Integration role**: Matches several vendor/model combinations tied to ANX7530/Jupiter IDs; returns `5000`.
- **Risks**: Broad vendor/model matching without product checks may overlap edge EDIDs; inactive spec table can drift stale.
- **Study notes**: Canonical LCD handheld profile; useful baseline for other LCD scripts.

### `sources/gaming/gamescope/scripts/00-gamescope/displays/valve.steamdeck.oled.lua`
- **Purpose**: Defines two Steam Deck OLED profiles (SDC and BOE) with shared HDR policy and refresh set.
- **Key symbols/config**: Shared `steamdeck_oled_hdr` (`supported=true`, `force_enabled=true`), curated `steamdeck_oled_refresh_rates`, per-panel `vfps` tables used via `adjust_front_porch`.
- **Dependencies**: `gamescope.modegen.adjust_front_porch`, `calc_vrefresh`, `zero_index`, logging helpers.
- **Integration role**: Two separate known displays: SDC matches `product=0x3003`, BOE matches `product=0x3004`; both return priority `5100` to outrank LCD profile.
- **Risks**: Critical dependence on manual `vfps` table correctness and `refresh-45` indexing; typo in comments (`priorty`) is harmless but indicates manual maintenance.
- **Study notes**: Strong example of per-panel tuning with explicit priority strategy to avoid misclassification as LCD.

### `sources/gaming/gamescope/scripts/00-gamescope/displays/zotac.zone.oled.lua`
- **Purpose**: Adds ZOTAC Zone AMOLED profile (DXQ7D0023 class) with HDR and colorimetry from panel spec.
- **Key symbols/config**: Refresh list `{60,72,90,120}`; HDR enabled/forced with specific luminance limits; fixed 1080x1920 timings in modegen.
- **Dependencies**: `gamescope.modegen` timing/clock helpers, `gamescope.eotf.gamma22`.
- **Integration role**: Matches either `ZDZ/ZDZ0501` or `DXQ/DXQ7D0023` vendor/model pairs; returns `5000`.
- **Risks**: Comment/timing mismatch (`VFP=20, VSync=1, VBP=15` vs code `48,2,14`) should be verified; no product-id check may widen match surface.
- **Study notes**: Another OLED profile with strong resemblance to OneXPlayer timing/colorimetry constants, worth cross-validating for shared origin.

