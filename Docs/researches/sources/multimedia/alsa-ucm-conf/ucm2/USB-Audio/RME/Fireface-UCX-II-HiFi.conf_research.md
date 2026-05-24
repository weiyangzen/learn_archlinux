# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/RME/Fireface-UCX-II-HiFi.conf

Source group: `group-023045-bc4aa73ce5f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/RME/Fireface-UCX-HiFi.conf`

- **Purpose**
  - UCM2 HiFi profile for RME Fireface UCX (18x18), exposing a reduced set of practical PCM endpoints instead of every possible route.
  - Balances usability vs routing complexity: stereo, 4.0, 5.1, mono mic/instrument, stereo pairs, and 8-ch ADAT.

- **Important symbols/config**
  - `Include.pcm_split.File "/common/pcm/split.conf"`: imports `SplitPCM`/`SplitPCMDevice` macros.
  - `Macro [ ... ]` defines reusable split PCMs:
    - Playback: `ucx_stereo_out`, `ucx_surround40_out`, `ucx_surround51_out`, `ucx_adat_out`
    - Capture: `ucx_mono_in`, `ucx_stereo_in`, `ucx_adat_in`
  - Fixed format: `S24_3LE` across all splits.
  - Device sections map logical names to hardware channels:
    - Analog out: `Headphones` (6/7), `Line 1..3` (0..5), `Line 4` (4.0), `Line 5` (5.1)
    - Analog in: `Mic 1/2` (0/1 mono), `Line 6/7` (2/3 mono), `Line 8/9` (4/5, 6/7 stereo)
    - Digital consumer: `SPDIF 1..4` (coax + optical)
    - Digital pro: `Direct 1/2` (ADAT out/in)
  - `ConflictingDevice` prevents overlapping use (e.g., surround vs line pairs, optical S/PDIF vs ADAT on shared optical channels).

- **Dependencies**
  - Strong dependency on `/common/pcm/split.conf` macro behavior and syntax.
  - Assumes kernel-exposed UCX channel order exactly matches comments/mappings.

- **Integration role**
  - Referenced by the parent `Fireface-UCX.conf` as its `HiFi` use case file.
  - Provides user-facing ALSA UCM device graph that desktop audio/session managers consume.

- **Risks**
  - Repeated key typo `PlackbackPriority` (instead of `PlaybackPriority`) may be ignored by parser, affecting ordering/selection.
  - Many ADAT channel positions marked `UNKNOWN`; channel semantics are intentionally generic but can reduce auto-routing clarity.
  - Any firmware/driver channel reorder would silently break logical labeling.

- **Study notes**
  - Optical output dual-use is modeled explicitly via conflicts (`SPDIF 2` vs `Direct 1`), a key design pattern.
  - Surround profiles are implemented as separate logical devices, not dynamic channel-mode switching on one endpoint.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/RME/Fireface-UCX-II-HiFi.conf`

- **Purpose**
  - HiFi UCM2 profile for Fireface UCX II (20x20), same simplification strategy as UCX but with expanded digital I/O map.

- **Important symbols/config**
  - Imports `split.conf` and defines UCX II-specific split PCMs:
    - Playback: `ucx2_stereo_out`, `ucx2_surround40_out`, `ucx2_surround51_out`, `ucx2_adat_out`
    - Capture: `ucx2_mono_in`, `ucx2_stereo_in`, `ucx2_adat_in`
  - Fixed `S24_3LE`, `HWChannels 20`.
  - Digital channel layout differs from UCX:
    - Coax AES3/S/PDIF: 8/9
    - XLR AES3: 10/11
    - Optical S/PDIF or ADAT starts at 12
  - Additional sections vs UCX:
    - `SPDIF 4` (AES3 XLR output) and `SPDIF 5` (AES3 XLR input).
  - Conflict model:
    - `SPDIF 2` conflicts with `Direct 1` due to shared optical output channels 12/13.

- **Dependencies**
  - `/common/pcm/split.conf` for split macro expansion.
  - Relies on UCX II driver channel indexing as documented in parent file.

- **Integration role**
  - Loaded by `Fireface-UCX-II.conf` as default `HiFi` use case.
  - Defines endpoint names and priorities that policy engines use for default device choice.

- **Risks**
  - Same recurring `PlackbackPriority` typo risk.
  - Comment typo `AES3 XLR Ouptut` is harmless functionally but can propagate UI/document confusion.
  - `UNKNOWN` channel positions on ADAT are practical but non-descriptive for auto channel-role inference.

- **Study notes**
  - This file is largely a channel-expanded evolution of UCX HiFi, with explicit AES3 XLR paths separating consumer/professional digital routes.
  - Useful diff target for understanding UCX→UCX II hardware abstraction changes in UCM.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/RME/Fireface-UCX-II.conf`

- **Purpose**
  - Top-level UCM card profile for Fireface UCX II: documentation + use-case binding + direct multi-channel macro setup.

- **Important symbols/config**
  - `Comment "Fireface UCX II"` and extensive inline channel/connector documentation.
  - `SectionUseCase."HiFi"` points to `/USB-Audio/RME/Fireface-UCX-II-HiFi.conf`.
  - `Include.dhw.File "/common/directm.conf"` and `Macro.0.DirectUseCase { Id="Direct" PlaybackChannels=20 CaptureChannels=20 }`.

- **Dependencies**
  - Depends on:
    - the HiFi child file for endpoint definitions,
    - `/common/directm.conf` for direct-use-case macro implementation.

- **Integration role**
  - Entry point UCM file selected for the UCX II card.
  - Bridges static hardware description and dynamic use-case files.

- **Risks**
  - Documentation comments are critical to maintainers; typo `ADATA OUT` (likely `ADAT OUT`) can mislead but not break runtime.
  - If playback/capture channel counts diverge from kernel reporting, direct use case behavior can mismatch expectations.

- **Study notes**
  - Clean separation: card-level identity and hardware map here; all practical routing policy in HiFi child file.
  - Good canonical map for validating all `ChannelN` assignments in the HiFi config.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/RME/Fireface-UCX.conf`

- **Purpose**
  - Top-level UCM card profile for original Fireface UCX (18x18), equivalent structure to UCX II card file.

- **Important symbols/config**
  - `SectionUseCase."HiFi"` references `/USB-Audio/RME/Fireface-UCX-HiFi.conf`.
  - Includes `/common/directm.conf`.
  - Declares `Macro.0.DirectUseCase { Id="Direct" PlaybackChannels=18 CaptureChannels=18 }`.
  - Inline comments define channel map and physical connectors (including optical dual-use channels 10/11 for S/PDIF out).

- **Dependencies**
  - Child HiFi profile plus `directm.conf` macro definitions.

- **Integration role**
  - Main UCX card descriptor and use-case router.
  - Anchors the UCX-specific channel count used by direct mode and policy layers.

- **Risks**
  - Any drift between documented channel map and real driver map causes downstream logical-device miswiring in HiFi profile.
  - Optical multiplexing (ADAT vs S/PDIF) requires correct conflicts in child file; parent comments alone do not enforce safety.

- **Study notes**
  - Serves as the 18-channel baseline; compare with UCX II file to understand incremental digital path additions and channel-offset shifts.

