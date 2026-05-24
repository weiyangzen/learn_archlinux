# Research: sources/graphics/mesa/src/amd/lanczoslib/lanczosFilter/src/lanczosFilterGenerator.cpp

Source group: `group-020737-f141802a3fa9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/lanczoslib/lanczosFilter/src/lanczosFilterGenerator.cpp`

**Purpose**
- Implements Lanczos/Sinc coefficient generation for polyphase scaling filters, plus float→fixed-point quantization for hardware-friendly coefficient tables.

**Important symbols/configuration**
- Core kernels: `Sinc(input)`, `Lanczos(input, attenuation)`.
- Coefficient generators:
  - `GenerateLanczosCoeff(float*..., attenuation, kernelInterval, taps, phases, CoefType)`
  - `GenerateSincCoeff(...)`
  - Overload `GenerateLanczosCoeff(float*..., scalingRatio, tapCount, phaseCount, kernelInterval, attenuation, sharpness)` that auto-selects mode/params.
- Mapping helpers:
  - `Ratio2Attenuation(ratio, sharpness)` uses `LancUpScaledBTable` and `LancDownScaledBTable`.
  - `Ratio2CuttOff(ratio)` uses polynomial `PCoef0..3` (comment says equation valid for 8-tap only).
- Quantization path:
  - `ConvertScalingCoeffsToUint(...)` with `QuantFrac=10`, `CoefOutFrac=12`.
  - `MaxLoc(...)` used for error redistribution.
- Tuning constants include dB presets (`UpdB*`, `DowndB*`), sharpness bounds (`-50..50`), threshold ratios (`0.8`, `1.0`), and tiny `Epsilon`.

**Dependencies**
- Local header: `lanczosFilterGenerator.h`.
- C math: `<math.h>`, `M_PI`, `sin`, `pow`, `fabs`.
- Uses local typedefs (`uint32`, `int32`, etc.) and class static tables.

**Integration role**
- This is the algorithmic core likely consumed by AMD/Mesa scaler setup code to produce phase/tap kernels at runtime or build-time, then quantize for programming display/scaler hardware.

**Risks / edge cases**
- No null checks for float input buffers in several generators (`GenerateLanczosCoeff` low-level, `GenerateSincCoeff`).
- Possible divide-by-zero if `sumPerPhase == 0` before normalization.
- `Interpolate` divides by `(sharpMax - sharpMin)`; assumes non-equal bounds.
- `ConvertScalingCoeffsToUint` adjusts `loc` and `loc-1`; safeguard exists, but correctness depends on `numTaps >= 2`.
- `Ratio2CuttOff` is documented for 8-tap only, but called in generalized paths (including non-8 tap branch), which may be approximation-sensitive.
- Heavy use of hand-tuned tables/magic values; maintenance and portability risk if tuning assumptions change.

**Study notes**
- Read `Ratio2Attenuation` as piecewise logic across upscaling (`ratio>=1`), strong downscale (`ratio<0.8`), and transition region.
- The second `GenerateLanczosCoeff` is the policy layer; first overload is the pure kernel sampler/normalizer.
- Quantization only iterates `numPhases/2 + 1`, implying symmetry assumptions in downstream consumer.

---

## FILE: `sources/graphics/mesa/src/amd/lanczoslib/lanczosFilter/src/lanczosFilterGenerator.h`

**Purpose**
- Declares `LanczosFilterGenerator` API and all static tuning constants/tables for Lanczos filter synthesis.

**Important symbols/configuration**
- `enum class CoefType`: `ModifiedLanczos`, `StandardLanczos`, `TruncatedLanczos`, `TruncatedSinc`.
- Public API:
  - Two `GenerateLanczosCoeff` overloads (direct params vs ratio-driven policy).
  - `GenerateSincCoeff`, `ConvertScalingCoeffsToUint`, `Ratio2Attenuation`, `Ratio2CuttOff`, `MaxLoc`.
- Static configuration:
  - Table dimensions: `UpdBScales/Points`, `DowndBScales/Points`.
  - Sharpness range and dB anchors.
  - Polynomial coefficients and lookup tables.
- Class is effectively static-only: ctor/dtor are private.

**Dependencies**
- `<stdint.h>` only.
- Defines local integer typedef aliases (`uint16`, `uint32`, etc.) used across implementation.

**Integration role**
- Provides a compact, reusable interface for scaler coefficient generation in AMD’s Lanczos library, separating API contract from implementation/tuning data.

**Risks / notes**
- Typo persists in API name `Ratio2CuttOff` (not `Cutoff`), so external callers must match exact spelling.
- Typedef aliases may collide with broader codebase conventions if included widely.
- Header exposes many implementation-tuning constants as protected statics; subclassing could couple external code to internal tuning structure.

