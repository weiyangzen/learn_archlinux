# Research: sources/multimedia/libcamera/src/ipa/mali-c55/algorithms/meson.build

Source group: `group-025398-bdea811de763`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/src/ipa/mali-c55/algorithms/agc.cpp`
- **Purpose:** Implements Mali-C55 AGC/AEC using histogram-derived mean luminance, with support for auto/manual exposure and gain control paths.
- **Important symbols/configuration:** `kNumHistogramBins=256`, digital gain limits (`kMinDigitalGain`, `kMaxDigitalGain` via `UQ<5,8>`), `AgcStatistics::decodeBinValue()`, Bayer-plane remap in `setBayerOrderIndices()`, histogram setup blocks (`AexpHist`, `AexpIhist`, weights), `calculateNewEv()` from `AgcMeanLuminance`.
- **Dependencies:** `libipa/agc_mean_luminance.h`, `libipa/histogram.h`, fixed-point helpers, colour utilities (`rec601LuminanceFromRGB`, `estimateCCT`), libcamera controls/properties, Mali C55 params/stats structures.
- **Integration role:** 
  - `init()` exposes control ranges (`AeEnable`, `DigitalGain`) and merges AGC controls.
  - `configure()` seeds active AGC state and limits from sensor config.
  - `prepare()` writes ISP digital gain every frame; writes histogram collection config on first frame.
  - `process()` parses stats, computes temperature and next exposure/gain split, updates active auto state, and publishes metadata.
- **Risks:** Hard-coded histogram layout assumptions; potential dependence on exact ISP histogram tap/skip settings; manual exposure conversion depends on valid `lineDuration`; metadata reports applied-frame values while state writes future-frame targets (pipeline-lag sensitivity).
- **Study notes:** Cross-check with `AgcMeanLuminance` tuning parsing and EV split logic; verify frame-context timing contract (which frame’s exposure/gains are in `frameContext`).

### `sources/multimedia/libcamera/src/ipa/mali-c55/algorithms/agc.h`
- **Purpose:** Declares AGC algorithm class and helper stats parser for Mali-C55 IPA.
- **Important symbols/configuration:** `AgcStatistics` (histograms + Bayer index mapping + bin decode), `Agc` class overriding IPA lifecycle (`init/configure/queueRequest/prepare/process`), `estimateLuminance()` override for mean-luminance base class.
- **Dependencies:** `Algorithm` base, `IPAContext`, `BayerFormat`, `AgcMeanLuminance`, `Histogram`.
- **Integration role:** Interface contract used by module registration and IPA dispatcher.
- **Risks:** `AgcStatistics` assumes index members are initialized via `setBayerOrderIndices()` before parsing.
- **Study notes:** Good entry point to map AGC public flow before deep-diving implementation.

### `sources/multimedia/libcamera/src/ipa/mali-c55/algorithms/algorithm.h`
- **Purpose:** Defines Mali-C55-specific algorithm base type and a convenience union for parameter block pointer casting.
- **Important symbols/configuration:** `class Algorithm : libcamera::ipa::Algorithm<Module>`, `union mali_c55_params_block` with typed views (`aexp_hist`, `digital_gain`, `awb_*`, `mesh_shading_*`, etc.).
- **Dependencies:** Kernel UAPI header `mali-c55-config.h`, IPA generic algorithm template, local `module.h`.
- **Integration role:** Shared glue layer for all algorithms under `ipa::mali_c55::algorithms`.
- **Risks:** Union-based aliasing requires strict correctness of selected block type; misuse can silently corrupt params.
- **Study notes:** Inspect `MaliC55Params::block<T>()` implementation to understand how this union is consumed.

### `sources/multimedia/libcamera/src/ipa/mali-c55/algorithms/awb.cpp`
- **Purpose:** Implements grey-world AWB using ISP zone averages of `R/G` and `B/G`, with startup fast adaptation and later damping.
- **Important symbols/configuration:** `kNumStartupFrames=4`; AWB gains block mapping (`gain00..gain11`), AWB stats config (`tap_point`, `stats_mode=RGBG`, ratio bounds in Q4.8, full 15x15 zones), damping speed (`1.0` startup, `0.2` steady-state).
- **Dependencies:** fixed-point helpers (`UQ<4,8>`), Mali C55 AWB stats structs, libcamera controls metadata.
- **Integration role:** 
  - `configure()` initializes neutral gains.
  - `prepare()` writes gains each frame and static AWB config on first frame.
  - `process()` aggregates valid zones, compensates ratios by gains used when stats were generated, computes next gains, updates metadata/logs.
- **Risks:** No explicit null-check on `stats`; possible divide-by-zero risk if computed ratios become zero; simple global averaging may be unstable under mixed lighting despite damping.
- **Study notes:** Compare with other libcamera AWB implementations for robust outlier rejection and illuminant priors.

### `sources/multimedia/libcamera/src/ipa/mali-c55/algorithms/awb.h`
- **Purpose:** Declares AWB algorithm interface and helper param-fill methods.
- **Important symbols/configuration:** `Awb` overrides `configure/prepare/process`; private helpers `fillGainsParamBlock()` and `fillConfigParamBlock()`.
- **Dependencies:** local `algorithm.h`, `ipa_context.h`.
- **Integration role:** Defines AWB lifecycle integration points used by IPA algorithm registry.
- **Risks:** Header is thin; correctness depends on frame-context timing and stats validity assumptions in `.cpp`.
- **Study notes:** Use alongside `awb.cpp` to trace per-frame state handoff (`activeState` vs `frameContext`).

### `sources/multimedia/libcamera/src/ipa/mali-c55/algorithms/blc.cpp`
- **Purpose:** Implements static black-level correction (sensor offset) setup and metadata reporting.
- **Important symbols/configuration:** offsets `offset00/01/10/11`, max bound `0xfffff` (20-bit), optional fallback from `sensor.blackLevel`, first-frame-only parameter write (`MaliC55Blocks::Bls`), metadata conversion by right-shift 4 bits.
- **Dependencies:** tuning via `ValueNode`, libcamera controls, Mali C55 params block types.
- **Integration role:** Initializes BLC from tuning/config, injects ISP parameters once, reports `SensorBlackLevels` in metadata.
- **Risks:** Applies metadata channel order without Bayer-order remap (`TODO` noted); if tuning absent and fallback not set, BLC may remain unset.
- **Study notes:** Verify how driver defaults behave when BLC block is not written.

### `sources/multimedia/libcamera/src/ipa/mali-c55/algorithms/blc.h`
- **Purpose:** Declares BlackLevelCorrection algorithm and state.
- **Important symbols/configuration:** `kMaxOffset`, `tuningParameters_` gate, lifecycle overrides (`init/configure/prepare/process`), per-channel offset storage.
- **Dependencies:** `algorithm.h`, `params.h` plus IPA context types.
- **Integration role:** API boundary for BLC algorithm registration/execution.
- **Risks:** State defaults rely on constructor/init sequence; partial initialization would be problematic if lifecycle contract breaks.
- **Study notes:** Confirm whether `params.h` also defines block enum/packing constraints relevant to `Bls`.

### `sources/multimedia/libcamera/src/ipa/mali-c55/algorithms/lsc.cpp`
- **Purpose:** Implements lens shading correction table loading from tuning and per-frame table-bank/alpha selection by color temperature.
- **Important symbols/configuration:** required `meshScale`; list of `sets` with `ct`, `r/g/b` tables; allowed table sizes 256 (16x16) or 1024 (32x32); max 3 color-temperature sets; packed mesh storage by color bank in `mesh_`; `findBankAndAlpha()` linear interpolation on clamped CT.
- **Dependencies:** tuning `ValueNode`, `IPAContext` (`activeState.agc.temperatureK`), Mali C55 mesh shading config/selection blocks.
- **Integration role:** 
  - `init()` validates and packs LSC tables.
  - `prepare()` writes selection each frame, and writes full mesh config on first frame.
  - Coupled to AGC-produced color temperature for adaptive shading table blending.
- **Risks:** Implicit assumption that `colourTemperatures_` ordering matches tuning list order (no explicit sort); if unordered input, interpolation band selection can be incorrect. Also depends on AGC temperature availability/quality.
- **Study notes:** Check tuning format expectations for sorted `ct`; verify mesh packing semantics against driver docs.

### `sources/multimedia/libcamera/src/ipa/mali-c55/algorithms/lsc.h`
- **Purpose:** Declares LSC algorithm state and helpers.
- **Important symbols/configuration:** channel offsets (`kRedOffset=0`, `kGreenOffset=1024`, `kBlueOffset=2048`), mesh buffer size `3072`, `colourTemperatures_`, `meshScale_`, `meshSize_`, helper methods for config/selection and CT interpolation.
- **Dependencies:** `algorithm.h`, STL tuple/vector/map headers.
- **Integration role:** Holds parsed mesh+tuning state used during frame preparation.
- **Risks:** Fixed mesh buffer sizing assumes max 32x32 and up to 3 banks; future format expansion would require structural changes.
- **Study notes:** Confirm whether `std::map` include is actually needed (appears unused here).

### `sources/multimedia/libcamera/src/ipa/mali-c55/algorithms/meson.build`
- **Purpose:** Build-system source list for Mali-C55 IPA algorithms.
- **Important symbols/configuration:** `mali_c55_ipa_algorithms = files([...])` includes `agc.cpp`, `awb.cpp`, `blc.cpp`, `lsc.cpp`.
- **Dependencies:** Meson build graph for the IPA module.
- **Integration role:** Controls which algorithm translation units are compiled/linked into this IPA target.
- **Risks:** Missing new algorithm files here would silently exclude functionality at build time.
- **Study notes:** When adding/removing algorithms, this file is the first consistency checkpoint.

