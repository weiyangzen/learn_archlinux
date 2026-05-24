# Research: sources/gaming/mangohud/tests/gpu_metrics_invalid

Source group: `group-017913-c32e4b3ac23c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/gaming/mangohud/tests/gpu_metrics](/home/sansha/Github/learn_archlinux/sources/gaming/mangohud/tests/gpu_metrics)
- **Purpose**: Binary fixture representing a valid dGPU metrics blob for parser tests.
- **Important symbols/config**: First 4 bytes decode as `structure_size=0x0078 (120)`, `format_revision=1`, `content_revision=3`, matching `gpu_metrics_v1_3` expectations in `AMDGPU::get_instant_metrics`.
- **Dependencies**: Consumed by AMDGPU binary parser logic in [amdgpu.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/mangohud/src/amdgpu.cpp) and struct layout in [amdgpu.h](/home/sansha/Github/learn_archlinux/sources/gaming/mangohud/src/amdgpu.h).
- **Integration role**: Regression sample for assertions in `test_amdgpu_get_instant_metrics` (load/power/clocks/temps/throttling decode).
- **Risks**: Fixture is raw packed data; parser/struct-layout changes can silently invalidate expected values.

## FILE: [sources/gaming/mangohud/tests/gpu_metrics_apu](/home/sansha/Github/learn_archlinux/sources/gaming/mangohud/tests/gpu_metrics_apu)
- **Purpose**: Binary fixture for valid APU metrics parsing path.
- **Important symbols/config**: Header bytes decode as `structure_size=0x0080 (128)`, `format_revision=2`, `content_revision=2`, targeting `v2.x` logic (APU-specific power/temp/throttle handling).
- **Dependencies**: Same AMDGPU parser paths; uses `IS_VALID_METRIC` fallback behavior for fields like CPU power/temp.
- **Integration role**: Backs APU assertions in `test_amdgpu_get_instant_metrics` (GPU+CPU power, SOC/APU temps, throttle flags).
- **Risks**: Strongly tied to current interpretation of `v2_2/v2_3`; fallback precedence changes may break expected outputs.

## FILE: [sources/gaming/mangohud/tests/gpu_metrics_invalid](/home/sansha/Github/learn_archlinux/sources/gaming/mangohud/tests/gpu_metrics_invalid)
- **Purpose**: Negative fixture intended to fail validity/parsing checks.
- **Important symbols/config**: Starts with zeroed header fields (`structure_size=0` etc.), which should trigger invalid-header rejection paths.
- **Dependencies**: Validation/guard clauses in AMDGPU parser (`header.structure_size < sizeof(header)`, unsupported/short-read cases).
- **Integration role**: Used by `test_amdgpu_verify_metrics` as a corruption/unsupported-format case.
- **Risks**: If validation API changes or is removed, this fixture may no longer be exercised meaningfully.

## FILE: [sources/gaming/mangohud/tests/params.py](/home/sansha/Github/learn_archlinux/sources/gaming/mangohud/tests/params.py)
- **Purpose**: Consistency checker ensuring overlay options are present in docs/sample config and defaults match C++ defaults.
- **Important symbols/config**:
  - `Test` class orchestrates all checks in constructor.
  - `ignore_params` whitelist exceptions.
  - `get_options()` parses `OVERLAY_PARAM_BOOL/CUSTOM` from `overlay_params.h`.
  - `get_param_defaults()` regex-extracts `set_param_defaults` body from `overlay_params.cpp`, normalizes color/fps/list formats.
  - `find_options_in_readme()` and `find_options_in_conf()` do presence/default checks.
- **Dependencies**: Relative paths to `../src/overlay_params.h`, `../src/overlay_params.cpp`, `../README.md`, `../data/MangoHud.conf`; Python `re` (and `subprocess`, currently unused).
- **Integration role**: Acts as a QA guard for doc/config drift vs source defaults.
- **Risks**: Regex/string parsing is brittle against C++ formatting/refactors; substring-based option search can produce false positives/negatives.

## FILE: [sources/gaming/mangohud/tests/test_amdgpu.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/mangohud/tests/test_amdgpu.cpp)
- **Purpose**: CMocka unit tests for AMDGPU metrics validation, instant parsing, sample aggregation, and copy path.
- **Important symbols/config**:
  - Tests: `test_amdgpu_verify_metrics`, `test_amdgpu_get_instant_metrics`, `test_amdgpu_get_samples_and_copy`, `test_amdgpu_get_metrics`.
  - Uses `amdgpu_common_metrics` assertions for concrete decoded values.
  - Constructor call `AMDGPU("", 0x744c, 0x1002)` simulates AMD vendor/device IDs.
- **Dependencies**: `cmocka`, `../src/amdgpu.h`, binary fixtures in `tests/`.
- **Integration role**: Intended parser regression suite for different metrics blob variants and throttle-bit behavior.
- **Risks**:
  - Current repo state shows meson test block commented out, so this suite is not actively wired into default builds.
  - Test references `verify_metrics(...)`, but current `amdgpu.h/.cpp` visible APIs don’t expose that method, indicating probable drift/staleness.
  - Local `metrics_path` variable assignments in test are not connected to current `AMDGPU::gpu_metrics_path` member flow, further suggesting outdated harness assumptions.

**Study notes**
- This group is mainly fixture-driven parser regression coverage, but appears partially stale against current AMDGPU implementation/build wiring.
- Best follow-up for source research: inspect commit history around `test_amdgpu.cpp` vs `amdgpu.cpp` API changes and any prior `verify_metrics` implementation.

