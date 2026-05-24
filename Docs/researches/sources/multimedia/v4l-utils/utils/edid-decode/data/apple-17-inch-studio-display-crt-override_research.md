# Research: sources/multimedia/v4l-utils/utils/edid-decode/data/apple-17-inch-studio-display-crt-override

Source group: `group-026305-aa1891d18160`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## group-026305-aa1891d18160 Research Notes

### `sources/multimedia/v4l-utils/utils/edid-decode/data/acer-xb321hk-dp`
- **Purpose/integration:** Raw DP EDID fixture for Acer XB321HK; used to validate baseline EDID + CTA parsing.
- **Important symbols/config:** Visible monitor name `XB321HK`; includes detailed timing blocks and one extension region.
- **Dependencies/risks/study notes:** Exercises DP-path decode logic; risk is binary-only context (no metadata). Compare against other Acer UHD DP captures for timing/extension differences.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/acer-xv273k-corrected_difdb`
- **Purpose/integration:** “Corrected” Acer XV273K EDID variant likely normalized for DisplayID/CTA consistency checks.
- **Important symbols/config:** Name `XV273K`; longer extension payload than base fixtures, likely includes richer HDR/VRR capability descriptors.
- **Dependencies/risks/study notes:** Useful for regression vs non-corrected XV273K files; confirm parser behavior on corrected data vs original/corrupted dumps.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/acer-xv273k-dp1`
- **Purpose/integration:** DP1-side EDID for XV273K, likely one branch of multi-link or port-specific behavior.
- **Important symbols/config:** `XV273K` string; contains extension block content and nontrivial vendor data.
- **Dependencies/risks/study notes:** Pair with `dp2`, `tile0`, `tile1` to verify consistency and tile/port handling.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/acer-xv273k-dp1-corrupted`
- **Purpose/integration:** Intentionally corrupted/truncated DP1 dump for robustness testing.
- **Important symbols/config:** Repeated/duplicated fragment pattern indicates malformed concatenation.
- **Dependencies/risks/study notes:** Critical negative test for bounds checking, checksum/error reporting, and partial-block handling.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/acer-xv273k-dp1-tile0`
- **Purpose/integration:** Tile 0 EDID for tiled XV273K mode.
- **Important symbols/config:** `tile0` naming plus embedded tile/vendor descriptors (`ACR...`) indicate tiled topology metadata.
- **Dependencies/risks/study notes:** Must be analyzed with tile1 counterpart to validate tile coordinates and stitching semantics.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/acer-xv273k-dp2`
- **Purpose/integration:** DP2-side XV273K EDID fixture.
- **Important symbols/config:** Same model string with potentially different extension payload vs DP1.
- **Dependencies/risks/study notes:** Compare DP1/DP2 to detect per-port capabilities and parser sensitivity to small block deltas.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/acer-xv273k-dp2-corrupted`
- **Purpose/integration:** Corrupted DP2 sample for error-path validation.
- **Important symbols/config:** Mid-stream duplication and broken structure indicate malformed input.
- **Dependencies/risks/study notes:** Good for testing decoder resilience, especially extension boundary recovery.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/acer-xv273k-dp2-tile1`
- **Purpose/integration:** Tile 1 EDID pair for XV273K tiled configuration.
- **Important symbols/config:** `tile1` variant with tile-specific marker differences from tile0.
- **Dependencies/risks/study notes:** Validate tile index/position decoding; compare to tile0 for only tile fields changing.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/acer-xv273k-hdmi1`
- **Purpose/integration:** HDMI1 EDID for XV273K.
- **Important symbols/config:** `XV273K` monitor string; CTA extension likely differs from DP versions.
- **Dependencies/risks/study notes:** Compare HDMI1 vs HDMI2 and DP variants for transport-specific capability exposure.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/acer-xv273k-hdmi2`
- **Purpose/integration:** HDMI2 EDID fixture for same model.
- **Important symbols/config:** Similar identity fields with possible port-level CTA differences.
- **Dependencies/risks/study notes:** Validate per-input variation handling and consistency of product identity.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/aoc-c24g1-dp`
- **Purpose/integration:** AOC C24G1 DP EDID sample.
- **Important symbols/config:** Name `24G1WG4`; includes serial/model text descriptors and CTA extension.
- **Dependencies/risks/study notes:** Good mid-generation gaming monitor profile; compare against HDMI version for feature exposure deltas.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/aoc-c24g1-hdmi`
- **Purpose/integration:** HDMI EDID counterpart of AOC C24G1.
- **Important symbols/config:** Same model ID; CTA layout differs from DP variant.
- **Dependencies/risks/study notes:** Useful for parser tests around interface-dependent timings/audio blocks.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/apple-17-inch-studio-display-crt-override`
- **Purpose/integration:** Override EDID for legacy Apple 17" Studio CRT.
- **Important symbols/config:** Name `StudioDsply17`; older EDID style with CRT-era timing emphasis.
- **Dependencies/risks/study notes:** Exercises legacy analog-era descriptor parsing and override precedence logic.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/apple-applevision-750-override`
- **Purpose/integration:** Override EDID for AppleVision 750.
- **Important symbols/config:** `AplVision750` descriptor and old-style timing payload.
- **Dependencies/risks/study notes:** Legacy compatibility regression target; verify parser support for older descriptor patterns.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/apple-applevision-850-override`
- **Purpose/integration:** Override EDID for AppleVision 850.
- **Important symbols/config:** `AplVision850` and CRT-oriented timings.
- **Dependencies/risks/study notes:** Similar to 750 fixture; useful to confirm model-specific deltas decode correctly.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/apple-cinemahd-23-2006-dvi`
- **Purpose/integration:** Apple Cinema HD 23" (2006) DVI sample.
- **Important symbols/config:** Product/serial text (`Cinema HD`, `2A6222C4UG0`).
- **Dependencies/risks/study notes:** DVI-era EDID with likely minimal CTA complexity; compare with 2008 revision.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/apple-cinemahd-23-2008-dvi`
- **Purpose/integration:** 2008 revision of 23" Cinema HD DVI EDID.
- **Important symbols/config:** Same display name, different serial (`2A8212PMXMN`).
- **Dependencies/risks/study notes:** Good for generation-to-generation comparison of base descriptors.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/apple-cinemahd-30-dvi`
- **Purpose/integration:** Apple Cinema HD 30" DVI fixture.
- **Important symbols/config:** `Cinema HD`, serial-like `CY73602KXMP`; larger native timing profile.
- **Dependencies/risks/study notes:** Stress test for high-res single-link/dual-link era timing descriptors.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/apple-imac-27-inch-mid-2010`
- **Purpose/integration:** Built-in iMac panel EDID sample.
- **Important symbols/config:** `Color LCD` descriptor, compact EDID likely with minimal extension data.
- **Dependencies/risks/study notes:** Internal panel profile useful for laptop/all-in-one parsing path validation.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/apple-imac-retina-4k-21.5-inch-late-2015`
- **Purpose/integration:** Retina iMac 4K internal display EDID.
- **Important symbols/config:** `iMac` name; richer vendor blocks likely for modern timing/HDR-like data.
- **Dependencies/risks/study notes:** Good target for modern Apple private block handling without over-assuming undocumented fields.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/apple-imac-retina-5k-27-inch-2017-tile0`
- **Purpose/integration:** Tile0 EDID for 5K tiled iMac panel.
- **Important symbols/config:** Tile marker (`tile0`) with vendor string `APP...`.
- **Dependencies/risks/study notes:** Must decode alongside tile1; validates tile topology and per-tile identity.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/apple-imac-retina-5k-27-inch-2017-tile1`
- **Purpose/integration:** Tile1 companion EDID for same 5K iMac.
- **Important symbols/config:** Tile index differs (`......` marker in payload).
- **Dependencies/risks/study notes:** Verify only tile-specific sections differ from tile0.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/apple-macbookpro-16inch-2019`
- **Purpose/integration:** Internal panel EDID for MBP 16" 2019.
- **Important symbols/config:** `Color LCD`, panel ID `LP160WT1-SJA4`, serial-like string.
- **Dependencies/risks/study notes:** Useful for internal eDP + vendor data parsing; ensure text descriptor decoding robustness.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/apple-xdr-5k-tile0`
- **Purpose/integration:** Pro Display XDR 5K tiled config, tile0.
- **Important symbols/config:** `ProDisplayXDR`; very large extension-rich payload with multiple data blocks.
- **Dependencies/risks/study notes:** Heavy stress fixture for multi-extension, vendor-specific, and tile parsing.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/apple-xdr-5k-tile1`
- **Purpose/integration:** Tile1 partner for XDR 5K tiled setup.
- **Important symbols/config:** Same model identity with sparse tile1 base timings.
- **Dependencies/risks/study notes:** Pairwise validation of tile offsets and reduced tile1 descriptor sets.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/apple-xdr-6k`
- **Purpose/integration:** Non-split/full EDID sample for XDR 6K capabilities.
- **Important symbols/config:** `ProDisplayXDR`; extensive modern data blocks.
- **Dependencies/risks/study notes:** Core high-end reference for advanced CTA/DisplayID decoding paths.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/apple-xdr-6k-tile0`
- **Purpose/integration:** Explicit tile0 variant for XDR 6K.
- **Important symbols/config:** `tile0` and expanded vendor blocks (`APP/...` region).
- **Dependencies/risks/study notes:** Compare with non-tile and tile1 to validate role of tile metadata.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/apple-xdr-6k-tile1`
- **Purpose/integration:** Tile1 half of XDR 6K tiled pair.
- **Important symbols/config:** Sparse tile1 primary timings; identity retained.
- **Dependencies/risks/study notes:** Ensures parser handles asymmetric tile EDIDs cleanly.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/asus-pb287`
- **Purpose/integration:** ASUS PB287 EDID sample.
- **Important symbols/config:** Name `ASUS PB287`; includes UHD-era CTA extensions.
- **Dependencies/risks/study notes:** Useful mainstream 4K DP/HDMI-class feature baseline.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/asus-pq321-dp-tile0`
- **Purpose/integration:** ASUS PQ321 tiled DP tile0 dump.
- **Important symbols/config:** Name `PQ321`, `tile0`, embedded `ACI` vendor marker.
- **Dependencies/risks/study notes:** Legacy 4K tiled monitor reference; pair with missing tile1 from other groups if available.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/asus-vw246-hdmi`
- **Purpose/integration:** ASUS VW246 HDMI EDID.
- **Important symbols/config:** `VW246`, serial `92LMQS002302`.
- **Dependencies/risks/study notes:** Older HDMI-era profile for compatibility regression.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/asus-xg438q-dp`
- **Purpose/integration:** ASUS XG438Q DP fixture.
- **Important symbols/config:** `ASUS XG438`; modern CTA blocks and likely gaming features.
- **Dependencies/risks/study notes:** Good for high-refresh/high-bandwidth capability parsing checks.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/atlona-athd420-hdmi-override`
- **Purpose/integration:** EDID override for Atlona AT-HD420 converter/splitter.
- **Important symbols/config:** Date-like text `20121207`, product `AT-HD420`.
- **Dependencies/risks/study notes:** Converter EDID can mask sink capabilities; good for override behavior and intermediary-device profiles.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/chiyakeji-r1811-dp`
- **Purpose/integration:** DP EDID for Geekon/Chiyakeji X27Pro-like monitor.
- **Important symbols/config:** Name `Geekon X27Pro`; rich extension with modern descriptors.
- **Dependencies/risks/study notes:** Vendor with less-common IDs helps test broad manufacturer decoding.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/chiyakeji-r9a18-dp-tile1`
- **Purpose/integration:** Tile1 EDID for DP QQHD panel (`DXXXR499046S`).
- **Important symbols/config:** Name `DP QQHD`, tile marker `tile1`, vendor `RTK` block.
- **Dependencies/risks/study notes:** Useful for Realtek-based tiled pipeline parsing; compare with non-tiled variants when present.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/dell-2408wfp-dp`
- **Purpose/integration:** Dell 2408WFP DP EDID baseline.
- **Important symbols/config:** `DELL 2408WFP`, serial-like `G283H8BI21MS`.
- **Dependencies/risks/study notes:** Classic monitor profile for longstanding regression stability.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/dell-3007wfp-dvi`
- **Purpose/integration:** Dell 3007WFP DVI sample.
- **Important symbols/config:** `DELL 3007WFP`, serial `FK28568OG1J9`.
- **Dependencies/risks/study notes:** Older high-res DVI timing behavior; useful for legacy path tests.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/dell-e178wfp-vga`
- **Purpose/integration:** Analog VGA EDID for Dell E178WFP.
- **Important symbols/config:** `DELL E178WFP`; analog/basic timing-centric structure.
- **Dependencies/risks/study notes:** Ensures parser still handles minimal/legacy analog EDID types.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/dell-p2415q-dp`
- **Purpose/integration:** DP EDID for Dell P2415Q 4K monitor.
- **Important symbols/config:** `DELL P2415Q`; CTA block with UHD timings.
- **Dependencies/risks/study notes:** Compare with HDMI1.4/2.0 variants to verify capability progression.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/dell-p2415q-hdmi1.4`
- **Purpose/integration:** HDMI 1.4 mode EDID for P2415Q.
- **Important symbols/config:** Name unchanged; extension likely constrained vs DP/HDMI2.0.
- **Dependencies/risks/study notes:** Valuable for bandwidth-era feature gating tests.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/dell-p2415q-hdmi2.0`
- **Purpose/integration:** HDMI 2.0 EDID variant for P2415Q.
- **Important symbols/config:** Same display identity with expanded CTA capabilities.
- **Dependencies/risks/study notes:** Use diff vs HDMI1.4 to validate 2.0-specific block parsing.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/dell-up2715k-dp`
- **Purpose/integration:** Base DP EDID for Dell UP2715K.
- **Important symbols/config:** `DELL UP2715K`; high-res/tiled-era descriptors likely present.
- **Dependencies/risks/study notes:** Core reference for multi-cable 5K workflows.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/dell-up2715k-dp-switchresx`
- **Purpose/integration:** UP2715K EDID modified by SwitchResX tool.
- **Important symbols/config:** Explicit text `SwitchResX` in extension.
- **Dependencies/risks/study notes:** Important for parsing user-modified EDIDs and non-factory vendor blocks.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/dell-up2715k-dp1-optomedia-cmv535`
- **Purpose/integration:** UP2715K path through Optomedia CMV535 intermediary.
- **Important symbols/config:** Identity retained but payload appears reduced/translated.
- **Dependencies/risks/study notes:** Good for converter-induced EDID alteration analysis.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/dell-up2715k-dp1-tile1`
- **Purpose/integration:** UP2715K tile1 EDID.
- **Important symbols/config:** Tile-related markers and `DEL...` vendor string.
- **Dependencies/risks/study notes:** Pair with `dp2-tile0`; confirms tile index handling across links.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/dell-up2715k-dp2-tile0`
- **Purpose/integration:** UP2715K tile0 EDID on second DP link.
- **Important symbols/config:** Tile0 marker (`...  ...`), reduced payload.
- **Dependencies/risks/study notes:** Multi-cable tiled validation case; verify parser merges identities correctly.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/dell-up2718q-dp`
- **Purpose/integration:** Dell UP2718Q DP fixture.
- **Important symbols/config:** `DELL UP2718Q`; modern CTA block set.
- **Dependencies/risks/study notes:** Good for HDR-era single-panel UHD capability decoding.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/dell-up3218k-dp1-tile0`
- **Purpose/integration:** Dell UP3218K DP1 tile0 EDID.
- **Important symbols/config:** `DELL UP3218K`, tile0 marker and large vendor extension section.
- **Dependencies/risks/study notes:** High-complexity 8K-class tiled case; pair with dp2-tile1.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/dell-up3218k-dp2-tile1`
- **Purpose/integration:** UP3218K DP2 tile1 companion.
- **Important symbols/config:** Same base payload with tile index change.
- **Dependencies/risks/study notes:** Validate tile pair coherence and duplicate-block robustness.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/elo-4600l-hdmi`
- **Purpose/integration:** EDID for Elo ET4600L touch display via HDMI.
- **Important symbols/config:** `ELO ET4600L`, serial `1B2C3P00450`.
- **Dependencies/risks/study notes:** Commercial signage/touch profile; useful non-consumer capability mix.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/hisense-h9g-hdmi`
- **Purpose/integration:** Hisense H9G TV HDMI EDID.
- **Important symbols/config:** `HISENSE`; large CTA block (`wp`-like extension length) with TV-centric features.
- **Dependencies/risks/study notes:** Exercises consumer TV features and vendor-specific data parsing.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/hp-lp2275w-dp`
- **Purpose/integration:** HP LP2275w DP sample.
- **Important symbols/config:** `HP LP2275w`, serial `CNC8250GSS`.
- **Dependencies/risks/study notes:** Straightforward desktop monitor baseline for legacy DP.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/hp-lp2480zx-dp`
- **Purpose/integration:** HP LP2480zx DP EDID.
- **Important symbols/config:** `HP LP2480zx`, serial `3CM820000N`.
- **Dependencies/risks/study notes:** Reference for professional monitor class and classic CTA structure.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/hp-lp2480zx-hdmi`
- **Purpose/integration:** HDMI counterpart for LP2480zx.
- **Important symbols/config:** Same model identity with interface-specific extension layout.
- **Dependencies/risks/study notes:** Useful DP vs HDMI comparison for same hardware.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/kds-vs555-vga`
- **Purpose/integration:** Very old VGA EDID fixture (KDS VS555).
- **Important symbols/config:** Minimal, analog-era EDID with sparse descriptors.
- **Dependencies/risks/study notes:** Important for strict legacy compatibility; risk of ambiguous fields due age.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/kogan-kaled24144f-dp`
- **Purpose/integration:** Kogan KALED24144F DP EDID.
- **Important symbols/config:** `KALED24144F`; includes extension and detailed timing blocks.
- **Dependencies/risks/study notes:** Budget-brand device profile helps broaden vendor coverage.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/kogan-kaled24144f-hdmi`
- **Purpose/integration:** HDMI EDID for same Kogan model.
- **Important symbols/config:** Same display name with fuller CTA feature map than DP sample.
- **Dependencies/risks/study notes:** Compare with DP file for transport-dependent capabilities and mode lists.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-31mu97-override`
- **Purpose/integration:** Override EDID for LG 31MU97.
- **Important symbols/config:** `31MU97`; includes custom extension payload beyond base monitor data.
- **Dependencies/risks/study notes:** Override path regression; verify custom blocks parse and precedence works.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-32ud99-w-dp`
- **Purpose/integration:** LG 32UD99-W DP fixture.
- **Important symbols/config:** Name `LG HDR 4K`; modern CTA blocks likely HDR-enabled.
- **Dependencies/risks/study notes:** Mainstream HDR monitor reference; compare with HDMI file.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-32ud99-w-hdmi`
- **Purpose/integration:** HDMI EDID for 32UD99-W.
- **Important symbols/config:** Same `LG HDR 4K` identity, larger CTA capability set.
- **Dependencies/risks/study notes:** Good for HDMI feature block parsing (bandwidth/HDR differences).

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-34gn850b-dp`
- **Purpose/integration:** LG UltraGear 34GN850B DP EDID.
- **Important symbols/config:** `LG ULTRAGEAR`, serial `103NTLE9C488`.
- **Dependencies/risks/study notes:** High-refresh ultrawide profile; check parser handling of gaming-oriented modes.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-34wk95uw-dp`
- **Purpose/integration:** LG HDR 5K DP sample.
- **Important symbols/config:** `LG HDR 5K`; modern descriptors and extension data.
- **Dependencies/risks/study notes:** Key 5K non-Apple reference; compare overlay and TB tile variants.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-34wk95uw-overlay`
- **Purpose/integration:** Overlay/partial override EDID for 34WK95U-W.
- **Important symbols/config:** Sparse base block with preserved identity; includes custom short extension.
- **Dependencies/risks/study notes:** Tests overlay merging assumptions and parser behavior on intentionally stripped fields.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-34wk95uw-thunderbolt-dp1-tile0`
- **Purpose/integration:** Thunderbolt path DP1 tile0 for LG 5K.
- **Important symbols/config:** `GSM!w` vendor marker; tile0 metadata and extra extension segment.
- **Dependencies/risks/study notes:** Use with DP2 tile1 to validate TB-multiplexed tiled transport parsing.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-34wk95uw-thunderbolt-dp2-tile1`
- **Purpose/integration:** Thunderbolt DP2 tile1 companion.
- **Important symbols/config:** Minimal tile1 payload, same model identity.
- **Dependencies/risks/study notes:** Confirms asymmetric tile descriptors and tile index decode.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-55sj850v-hdmi`
- **Purpose/integration:** LG TV HDMI EDID (55SJ850V class).
- **Important symbols/config:** `LG TV`; broad CTA feature map for TV capabilities.
- **Dependencies/risks/study notes:** Consumer-TV behavior reference; inspect for HDR/audio/vendor blocks.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-55uh5c-hdmi`
- **Purpose/integration:** LG SIGNAGE UHD EDID.
- **Important symbols/config:** `LG SIGNAGE`; commercial panel capability structure.
- **Dependencies/risks/study notes:** Signage differs from consumer TV; useful for enterprise panel parsing paths.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-75uh5c-hdmi`
- **Purpose/integration:** Larger SIGNAGE variant, likely same family as 55UH5C.
- **Important symbols/config:** `LG SIGNAGE`; slightly different extension map size.
- **Dependencies/risks/study notes:** Compare with 55UH5C for size/model-specific capability deltas.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-88bh7d-hdmi`
- **Purpose/integration:** LG SIGNAGE 88BH7D HDMI EDID.
- **Important symbols/config:** Signage identity + dual detailed timing blocks.
- **Dependencies/risks/study notes:** Important for large-format display mode parsing and commercial CTA subsets.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-c8-hdmi`
- **Purpose/integration:** LG C8 OLED TV HDMI sample.
- **Important symbols/config:** `LG TV`; robust CTA with HDR/TV-centric data.
- **Dependencies/risks/study notes:** Strong regression case for OLED-era HDMI 2.0 features.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-l206wu-usb-dvi`
- **Purpose/integration:** LG L206WU over USB-DVI adapter path.
- **Important symbols/config:** `L206WU`; older DVI-style descriptors.
- **Dependencies/risks/study notes:** Useful mixed transport path (USB graphics adapter scenarios).

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-oled-c9-hdmi`
- **Purpose/integration:** LG OLED C9 HDMI EDID.
- **Important symbols/config:** `LG TV`; larger modern CTA with advanced feature flags.
- **Dependencies/risks/study notes:** Valuable for HDMI 2.1 transition-era parsing.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-oled-cx-hdmi`
- **Purpose/integration:** LG OLED CX HDMI EDID.
- **Important symbols/config:** `LG TV SSCR`; modern CTA block and updated vendor data vs C9.
- **Dependencies/risks/study notes:** Compare with C9 to identify generation-level feature encoding shifts.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-oled55b6v-hdmi`
- **Purpose/integration:** LG OLED55B6V HDMI fixture.
- **Important symbols/config:** `LG TV`; earlier OLED-era CTA structure.
- **Dependencies/risks/study notes:** Good historical comparison with later C8/C9/CX files.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-oled55b6v-hdmi-denon-avr-x2300w-hdmi`
- **Purpose/integration:** EDID seen through Denon AVR X2300W (intermediary device).
- **Important symbols/config:** Source identity string `DENON-AVR` replaces/augments sink identity.
- **Dependencies/risks/study notes:** Critical AVR passthrough case; highlights capability masking/aggregation risk.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-oled55e6v-hdmi`
- **Purpose/integration:** LG OLED55E6V HDMI EDID.
- **Important symbols/config:** `LG TV`; CTA payload with TV feature set.
- **Dependencies/risks/study notes:** Same family as B6V with potential model-tier differences for decoder comparison.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-ultrafine-5k-v1-thunderbolt-dp1-tile0`
- **Purpose/integration:** LG UltraFine 5K v1 TB DP1 tile0.
- **Important symbols/config:** `LG UltraFine`, serial `612NTCZ7M347`, `GSM` vendor markers.
- **Dependencies/risks/study notes:** Essential for TB tiled 5K handling; compare with dp2 tile1 and v2 generation.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-ultrafine-5k-v1-thunderbolt-dp2-tile1`
- **Purpose/integration:** UltraFine v1 TB DP2 tile1.
- **Important symbols/config:** Minimal tile1 EDID with same identity and tile index indicator.
- **Dependencies/risks/study notes:** Confirms parser behavior on reduced secondary-tile payloads.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-ultrafine-5k-v2-thunderbolt-dp1-tile0`
- **Purpose/integration:** UltraFine 5K v2 TB tile0 EDID.
- **Important symbols/config:** Serial `906NTCZA2979`; changed vendor block values vs v1.
- **Dependencies/risks/study notes:** Version-to-version comparison target for evolving Apple/LG TB metadata.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/lg-ultrafine-5k-v2-thunderbolt-dp2-tile1`
- **Purpose/integration:** UltraFine v2 tile1 companion.
- **Important symbols/config:** Tile1 reduced payload, identity retained.
- **Dependencies/risks/study notes:** Validate tile linkage and generation consistency.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/matrox-triplehead2go-dvi`
- **Purpose/integration:** Matrox TripleHead2Go EDID (multi-head adapter).
- **Important symbols/config:** Adapter-style timing list rather than single-panel identity.
- **Dependencies/risks/study notes:** Key for “virtual display” EDID behavior and unusual mode sets.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/microsoft-surfacebook`
- **Purpose/integration:** Surface Book internal panel EDID.
- **Important symbols/config:** Panel-like descriptor `HXTE133E27I3P`.
- **Dependencies/risks/study notes:** Internal eDP/laptop scenario; likely sparse extensions.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/oculus-rift-dk1-hdmi`
- **Purpose/integration:** Oculus Rift DK1 HDMI EDID.
- **Important symbols/config:** Name `Rift DK`; VR-specific timing profile likely narrow/custom.
- **Dependencies/risks/study notes:** Important non-monitor sink class for parser robustness.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/optomedia-cmv535-hdmi_dip00-v2018`
- **Purpose/integration:** CMV535 converter EDID profile for DIP `00` (2018 baseline).
- **Important symbols/config:** Device name `Converter`; DIP-specific capability mapping.
- **Dependencies/risks/study notes:** Use as baseline for firmware-date variants; intermediary devices can heavily rewrite EDID.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/optomedia-cmv535-hdmi_dip00-v20180312`
- **Purpose/integration:** CMV535 DIP00 dated 2018-03-12 variant.
- **Important symbols/config:** Same converter identity with updated descriptor strings/timings.
- **Dependencies/risks/study notes:** Compare with `v2018` and `v20180618` for firmware regression.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/optomedia-cmv535-hdmi_dip00-v20180618`
- **Purpose/integration:** CMV535 DIP00 dated 2018-06-18 sample.
- **Important symbols/config:** Includes altered DTD/CTA entries vs earlier builds.
- **Dependencies/risks/study notes:** Good for tracking firmware-induced mode block changes.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/optomedia-cmv535-hdmi_dip01-v2018`
- **Purpose/integration:** CMV535 DIP01 baseline EDID.
- **Important symbols/config:** Converter identity; DIP01 mode profile distinct from DIP00.
- **Dependencies/risks/study notes:** Validate parser on alternate switch configuration map.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/optomedia-cmv535-hdmi_dip01-v20180312`
- **Purpose/integration:** DIP01 firmware snapshot (2018-03-12).
- **Important symbols/config:** Similar structure with changed timing/extension values.
- **Dependencies/risks/study notes:** Version diff target for converter firmware behavior.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/optomedia-cmv535-hdmi_dip01-v20180618`
- **Purpose/integration:** DIP01 firmware snapshot (2018-06-18).
- **Important symbols/config:** Updated blocks; still converter-branded.
- **Dependencies/risks/study notes:** Helps ensure decode output stays stable across minor binary mutations.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/optomedia-cmv535-hdmi_dip10-v2018`
- **Purpose/integration:** CMV535 DIP10 baseline variant.
- **Important symbols/config:** Distinct CTA organization for DIP10.
- **Dependencies/risks/study notes:** Compare with DIP10 dated snapshot to verify reproducibility.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/optomedia-cmv535-hdmi_dip10-v20180312`
- **Purpose/integration:** CMV535 DIP10 dated 2018-03-12.
- **Important symbols/config:** Same converter identity, modified payload.
- **Dependencies/risks/study notes:** Useful for detecting firmware regressions in parser expectations.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/optomedia-cmv535-hdmi_dip11-v2018`
- **Purpose/integration:** CMV535 DIP11 baseline configuration.
- **Important symbols/config:** Converter string and DIP11-specific mode set.
- **Dependencies/risks/study notes:** Edge case for multiple DIP matrix profiles in one converter family.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/optomedia-cmv535-hdmi_dip11-v20180312`
- **Purpose/integration:** DIP11 dated 2018-03-12 profile.
- **Important symbols/config:** Similar structure, different timing payload and descriptor text.
- **Dependencies/risks/study notes:** Pairwise diff with baseline and `v20180731`.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/optomedia-cmv535-hdmi_dip11-v20180731`
- **Purpose/integration:** DIP11 dated 2018-07-31 profile.
- **Important symbols/config:** Further-updated CTA blocks.
- **Dependencies/risks/study notes:** Latest snapshot in this set; good end-point for evolution analysis.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/panasonic-tx65gxr900-hdmi`
- **Purpose/integration:** Panasonic TX65GXR900 TV HDMI EDID.
- **Important symbols/config:** `Panasonic-TV`; broad TV CTA extension map.
- **Dependencies/risks/study notes:** Useful large-TV feature parsing reference (HDR/audio/vendor data).

### `sources/multimedia/v4l-utils/utils/edid-decode/data/philips-ftv-hdmi1.4`
- **Purpose/integration:** Philips FTV HDMI 1.4 profile.
- **Important symbols/config:** `Philips FTV`; constrained capability map.
- **Dependencies/risks/study notes:** Compare with HDMI2.0 variant to validate protocol-generation differences.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/philips-ftv-hdmi2.0`
- **Purpose/integration:** Philips FTV HDMI 2.0 profile.
- **Important symbols/config:** Same identity with expanded extension set and newer block types.
- **Dependencies/risks/study notes:** Important for testing HDMI2.0-only parsing paths.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/planar-ix2790`
- **Purpose/integration:** Planar IX2790 EDID sample.
- **Important symbols/config:** `IX2790`; includes additional vendor extension content.
- **Dependencies/risks/study notes:** Good for mixed desktop monitor capabilities + custom blocks.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/realtek-r9a18-hdmi`
- **Purpose/integration:** Realtek-based HDMI EDID profile.
- **Important symbols/config:** Name `HDMI UHD HDR`; large capability byte ranges with vendor-oriented blocks.
- **Dependencies/risks/study notes:** Useful for chipset-generated EDID behaviors, not just panel OEM EDIDs.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/samsung-lu28r55-hdmi`
- **Purpose/integration:** Samsung LU28R55 monitor HDMI EDID.
- **Important symbols/config:** `LU28R55`, serial `H4ZMC00119`.
- **Dependencies/risks/study notes:** UHD monitor profile with HDMI-centric CTA map.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/samsung-q800t-hdmi2.0`
- **Purpose/integration:** Samsung Q800T HDMI2.0 EDID.
- **Important symbols/config:** `SAMSUNG`; feature set likely capped vs 2.1 profile.
- **Dependencies/risks/study notes:** Critical for split testing 2.0 vs 2.1 generation behavior.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/samsung-q800t-hdmi2.1`
- **Purpose/integration:** Samsung Q800T HDMI2.1 EDID.
- **Important symbols/config:** Expanded modern CTA with high-bandwidth feature markers.
- **Dependencies/risks/study notes:** Compare with HDMI2.0 and `game` variant for mode/profile switching effects.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/samsung-q800t-hdmi2.1-game`
- **Purpose/integration:** Q800T HDMI2.1 Game Mode EDID.
- **Important symbols/config:** Similar identity but altered extension payload and mode list.
- **Dependencies/risks/study notes:** Excellent dynamic-profile case; parser should not assume static capabilities per model.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/samsung-qm65h-hdmi`
- **Purpose/integration:** Samsung QM65H signage HDMI EDID.
- **Important symbols/config:** `SyncMaster`, serial-like `H1AK500000`.
- **Dependencies/risks/study notes:** Commercial display branch with signage-centric capabilities.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/samsung-qp82r-8k-hdmi4`
- **Purpose/integration:** Samsung QP82R 8K HDMI4 input profile.
- **Important symbols/config:** 8K class naming + HDMI4-specific capability block composition.
- **Dependencies/risks/study notes:** Input-specific EDID differences on 8K signage/TV platform are important regression targets.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/samsung-qp85a-8k-hdmi4`
- **Purpose/integration:** Samsung QP85A 8K HDMI4 EDID.
- **Important symbols/config:** `SyncMaster` identity with large modern extension map.
- **Dependencies/risks/study notes:** Compare with QP82R/Q800T for 8K feature encoding variations.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/samsung-ue40d8000yu-hmdi`
- **Purpose/integration:** Samsung UE40D8000YU HDMI EDID (filename typo `hmdi`).
- **Important symbols/config:** `SAMSUNG`; older TV-generation CTA layout.
- **Dependencies/risks/study notes:** Filename typo itself is a dataset hygiene risk; keep tests path-accurate.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/samsung-ue40ku6070-hdmi`
- **Purpose/integration:** Samsung UE40KU6070 HDMI profile.
- **Important symbols/config:** TV identity and mid-generation CTA block.
- **Dependencies/risks/study notes:** Good reference for 4K TV features before HDMI2.1 era.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/samsung-ue48ju7090-hdmi`
- **Purpose/integration:** Samsung UE48JU7090 HDMI EDID.
- **Important symbols/config:** Similar Samsung TV structure with model-specific feature bytes.
- **Dependencies/risks/study notes:** Compare across KU/KS series for incremental CTA changes.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/samsung-ue49ks8005-hdmi`
- **Purpose/integration:** Samsung UE49KS8005 HDMI EDID.
- **Important symbols/config:** TV identity + expanded modern block values.
- **Dependencies/risks/study notes:** Useful for HDR-capable KS-era capability parsing.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/samsung-ue55ks-hdmi`
- **Purpose/integration:** Samsung UE55KS HDMI sample.
- **Important symbols/config:** Similar extension family to KU/KS siblings.
- **Dependencies/risks/study notes:** Cross-check with `ue49ks8005` for panel-size/model variance.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/sharp-aquos-hdmi`
- **Purpose/integration:** Sharp AQUOS HDMI EDID.
- **Important symbols/config:** `SHARP HDMI`; includes multiple standard DTDs.
- **Dependencies/risks/study notes:** Useful mainstream TV EDID for vendor diversity coverage.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/sharp-lc70uq17u-hdmi1`
- **Purpose/integration:** Sharp LC70UQ17U HDMI1 input EDID.
- **Important symbols/config:** Per-port variant (`hdmi1`) with shared identity and input-specific extension size.
- **Dependencies/risks/study notes:** Pair with hdmi2/3/4 to validate port-dependent EDID differences.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/sharp-lc70uq17u-hdmi2`
- **Purpose/integration:** HDMI2 input EDID for same Sharp model.
- **Important symbols/config:** Similar base with differing extension-length byte.
- **Dependencies/risks/study notes:** Tests parser output determinism across small per-port changes.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/sharp-lc70uq17u-hdmi3`
- **Purpose/integration:** HDMI3 input EDID variant.
- **Important symbols/config:** Same identity, another extension layout increment.
- **Dependencies/risks/study notes:** Good sequential-input comparison case.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/sharp-lc70uq17u-hdmi4`
- **Purpose/integration:** HDMI4 input EDID variant.
- **Important symbols/config:** Similar payload family; per-port capability mapping.
- **Dependencies/risks/study notes:** Completes 4-port matrix for this model.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/sharp-lc70uq17u-vga`
- **Purpose/integration:** VGA EDID for same Sharp platform.
- **Important symbols/config:** `SHARP LCD`; analog/basic EDID structure.
- **Dependencies/risks/study notes:** Contrast with HDMI variants to ensure analog path parsing remains valid.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/sharp-pn465-dvi`
- **Purpose/integration:** Sharp PN-465 DVI/signage EDID.
- **Important symbols/config:** `PN-465`; multiple DTDs and extended descriptor area.
- **Dependencies/risks/study notes:** Useful large-format professional display profile.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/skyworth-50e780u-hdmi`
- **Purpose/integration:** Skyworth UHD TV HDMI EDID.
- **Important symbols/config:** `Skyworth UHD`; CTA map with TV-centric fields.
- **Dependencies/risks/study notes:** Vendor diversity case; check handling of non-major-brand quirks.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/sony-gdmf520-vga`
- **Purpose/integration:** Sony GDM-F520 CRT VGA EDID.
- **Important symbols/config:** `GDM-F520`, serial `2700677`; CRT timing-centric.
- **Dependencies/risks/study notes:** Important deep-legacy analog fixture.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/sony-kd55xd-hdmi`
- **Purpose/integration:** Sony KD55XD HDMI TV EDID.
- **Important symbols/config:** `SONY TV *02`; TV CTA extension map.
- **Dependencies/risks/study notes:** Useful Sony mid-era TV behavior reference.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/sony-snyc901-override`
- **Purpose/integration:** Sony override EDID variant (`snyc901`).
- **Important symbols/config:** `SONY TV`; override-style modified extension descriptors.
- **Dependencies/risks/study notes:** Test override ingestion and custom block handling.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/sony-snyd301-override`
- **Purpose/integration:** Another Sony override (`snyd301`) with different block ordering.
- **Important symbols/config:** Same identity, alternate detailed timing arrangement.
- **Dependencies/risks/study notes:** Compare with `snyc901` to ensure parser unaffected by descriptor reordering.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/sony-x900f-hdmi`
- **Purpose/integration:** Sony X900F HDMI EDID.
- **Important symbols/config:** `SONY TV *00`; large CTA block with modern TV features.
- **Dependencies/risks/study notes:** Good late-2010s TV reference for HDR-era parsing.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/vizio-e65e0-hdmi`
- **Purpose/integration:** Vizio E65-E1 HDMI EDID.
- **Important symbols/config:** Model text `E65-E1`; CTA extension includes TV feature matrix.
- **Dependencies/risks/study notes:** Useful US-market TV profile for interoperability testing.

### `sources/multimedia/v4l-utils/utils/edid-decode/data/vizio-m60c3-hdmi-onkyo-txnr555`
- **Purpose/integration:** Vizio display path through Onkyo TX-NR555 AVR.
- **Important symbols/config:** Identity text `TX-NR555` indicates AVR-advertised EDID.
- **Dependencies/risks/study notes:** Strong real-world passthrough scenario; parser/reporting should expose intermediary identity clearly.

---

### Cross-item synthesis (brief)
- This group is a **large EDID corpus** spanning monitors/TVs/converters, with many **paired variants**: `dp` vs `hdmi`, `tile0/tile1`, `override/overlay`, and `corrupted/corrected`.
- Highest-value study threads:  
  1. **Tiled display pairs** (Acer XV273K, Dell UP27/32, Apple XDR/iMac, LG 5K).  
  2. **Intermediary-device mutation** (Optomedia CMV535, AVR passthrough).  
  3. **Protocol-generation diffs** (HDMI 1.4 vs 2.0 vs 2.1, game mode variants).  
- Main risk area is assuming semantic meaning for opaque vendor bytes; keep conclusions anchored to visible descriptors, variant naming, and structural differences only.

