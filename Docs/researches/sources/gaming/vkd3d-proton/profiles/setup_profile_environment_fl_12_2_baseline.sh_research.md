# Research: sources/gaming/vkd3d-proton/profiles/setup_profile_environment_fl_12_2_baseline.sh

Source group: `group-018338-010e542ab6ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/profiles/PROFILES.md`
- **Purpose:** Generated specification document for all `VP_D3D12_*` Vulkan profiles used by vkd3d-proton, mapping D3D12 feature levels and vendor “maximum” targets to Vulkan API/version/extension/feature/property requirements.
- **Important symbols/configuration:** Profile IDs (`VP_D3D12_FL_11_0_baseline` … `VP_D3D12_maximum_radv`), support markers (`:heavy_check_mark:`, `:x:`, `:warning:`), required API version (`1.3.204`), plus large matrices for extensions, features, limits, queue families, and formats.
- **Dependencies:** Khronos Vulkan Profiles schema and Vulkan registry semantics; linked extension/feature definitions from Khronos spec pages.
- **Integration role:** Acts as the human-auditable contract for what each profile enforces/simulates; should correspond to generated profile JSON/code consumed by profile layer tooling and vkd3d-proton tests.
- **Risks:** Very large generated artifact is hard to review manually; drift risk if regenerated with different registry/tool versions; explicit TODOs (“missing sampler feedback”) indicate known incompleteness for FL 12.2 paths.
- **Study notes:** Treat this as generated output, not hand-authored logic. For behavior questions, correlate with generator inputs and runtime profile-layer behavior.

## `sources/gaming/vkd3d-proton/profiles/generate_profile_solution.sh`
- **Purpose:** Regenerates Vulkan profile artifacts and docs for this repo.
- **Important symbols/configuration:** `VULKAN_PROFILE_PREFIX` (defaults to `$HOME/.local`), calls `gen_profiles_solution.py` with `--registry .../vk.xml`, outputs to `profiles/vulkan` and `profiles/PROFILES.md`, enables `--validate --debug`.
- **Dependencies:** Python 3; Vulkan Profiles generator installed under `${VULKAN_PROFILE_PREFIX}/share/vulkan/registry`; local `khronos/Vulkan-Headers/registry/vk.xml`.
- **Integration role:** Build/maintenance entrypoint to refresh generated profile code/docs from registry + local profile inputs.
- **Risks:** Hardcoded registry path assumptions can break on different checkout layouts; no error handling around missing generator/registry files.
- **Study notes:** Reproducibility depends on exact generator + `vk.xml` version; pinning versions is important for stable diffs.

## `sources/gaming/vkd3d-proton/profiles/profile-test.cpp`
- **Purpose:** Ad-hoc runtime probe that iterates all Vulkan profiles and reports per-GPU support.
- **Important symbols/configuration:** Uses `vpGetProfiles`, `vpGetInstanceProfileSupport`, `vpCreateInstance`, `vpGetPhysicalDeviceProfileSupport`; sets app API to `VK_API_VERSION_1_3`.
- **Dependencies:** Vulkan loader/runtime; Khronos profiles API (`vulkan_profiles.h`); profile layer/environment configured externally.
- **Integration role:** Quick validation tool to check whether exposed GPUs satisfy each generated profile.
- **Risks:** Minimal failure handling (continues on many errors), no allocation/null checks, no strict pass/fail exit semantics, and no cleanup path for `props` (minor leak in short-lived tool).
- **Study notes:** Output format (`[RESULT] GPU: ..., Profile: ..., supported: yes/no`) is useful for scripting/log parsing during compatibility checks.

## `sources/gaming/vkd3d-proton/profiles/setup_profile_environment_common.sh`
- **Purpose:** Defines shared environment for running Vulkan Profiles layer in simulation mode against a selected profile.
- **Important symbols/configuration:**  
  `VK_INSTANCE_LAYERS=VK_LAYER_KHRONOS_validation:VK_LAYER_KHRONOS_profiles`  
  `VK_KHRONOS_PROFILES_PROFILE_FILE=$(pwd)/VP_D3D12_VKD3D_PROTON_profile.json`  
  `VK_KHRONOS_PROFILES_PROFILE_NAME=${PROFILE_NAME}`  
  `VK_KHRONOS_PROFILES_SIMULATE_CAPABILITIES=SIMULATE_API_VERSION_BIT,...`  
  Debug output directed to `/dev/null`.
- **Dependencies:** Khronos validation/profile layers installed; profile JSON in current working directory; `PROFILE_NAME` pre-set by caller script.
- **Integration role:** Centralized switchboard for all per-profile launcher scripts.
- **Risks:** Pathing depends on current directory (`$(pwd)` and relative source paths); suppressing debug file output can hide diagnostics; layer availability differs by system.
- **Study notes:** This script is intended to be sourced, not executed, so env vars persist for subsequent test/program runs.

## `sources/gaming/vkd3d-proton/profiles/setup_profile_environment_fl_11_0_baseline.sh`
- **Purpose:** Selects `VP_D3D12_FL_11_0_baseline` and loads common profile environment.
- **Important symbols/configuration:** `PROFILE_NAME=VP_D3D12_FL_11_0_baseline`.
- **Dependencies:** `profiles/setup_profile_environment_common.sh`.
- **Integration role:** Convenience preset for FL 11.0 baseline simulation/testing.
- **Risks:** Relative `source` path requires expected working directory/layout.
- **Study notes:** Pattern repeats for all feature-level/vendor presets.

## `sources/gaming/vkd3d-proton/profiles/setup_profile_environment_fl_11_1_baseline.sh`
- **Purpose:** Selects `VP_D3D12_FL_11_1_baseline` and loads common environment.
- **Important symbols/configuration:** `PROFILE_NAME=VP_D3D12_FL_11_1_baseline`.
- **Dependencies:** Common setup script.
- **Integration role:** FL 11.1 baseline preset.
- **Risks:** Same relative-path sourcing fragility.
- **Study notes:** Minimal wrapper by design.

## `sources/gaming/vkd3d-proton/profiles/setup_profile_environment_fl_12_0_baseline.sh`
- **Purpose:** Selects `VP_D3D12_FL_12_0_baseline`.
- **Important symbols/configuration:** `PROFILE_NAME=VP_D3D12_FL_12_0_baseline`.
- **Dependencies:** Common setup script.
- **Integration role:** FL 12.0 baseline preset.
- **Risks:** Same sourcing/path assumptions.
- **Study notes:** Use when testing minimum FL12.0-capable profile behavior.

## `sources/gaming/vkd3d-proton/profiles/setup_profile_environment_fl_12_0_optimal.sh`
- **Purpose:** Selects `VP_D3D12_FL_12_0_optimal`.
- **Important symbols/configuration:** `PROFILE_NAME=VP_D3D12_FL_12_0_optimal`.
- **Dependencies:** Common setup script.
- **Integration role:** FL 12.0 “optimal” (higher capability/perf-oriented) preset.
- **Risks:** Same sourcing/path assumptions.
- **Study notes:** Useful for comparing baseline vs optimal requirement deltas.

## `sources/gaming/vkd3d-proton/profiles/setup_profile_environment_fl_12_1_baseline.sh`
- **Purpose:** Selects `VP_D3D12_FL_12_1_baseline`.
- **Important symbols/configuration:** `PROFILE_NAME=VP_D3D12_FL_12_1_baseline`.
- **Dependencies:** Common setup script.
- **Integration role:** FL 12.1 baseline preset.
- **Risks:** Same sourcing/path assumptions.
- **Study notes:** Keeps per-profile invocation explicit and scriptable.

## `sources/gaming/vkd3d-proton/profiles/setup_profile_environment_fl_12_2_baseline.sh`
- **Purpose:** Selects `VP_D3D12_FL_12_2_baseline`.
- **Important symbols/configuration:** `PROFILE_NAME=VP_D3D12_FL_12_2_baseline`.
- **Dependencies:** Common setup script.
- **Integration role:** FL 12.2 baseline preset.
- **Risks:** Same sourcing/path assumptions; note from docs that FL12.2 profile has TODO gaps (sampler feedback).
- **Study notes:** Pair with profile docs to understand incomplete feature coverage.

## `sources/gaming/vkd3d-proton/profiles/setup_profile_environment_fl_12_2_optimal.sh`
- **Purpose:** Selects `VP_D3D12_FL_12_2_optimal`.
- **Important symbols/configuration:** `PROFILE_NAME=VP_D3D12_FL_12_2_optimal`.
- **Dependencies:** Common setup script.
- **Integration role:** FL 12.2 optimal preset.
- **Risks:** Same sourcing/path assumptions; inherits any FL12.2 TODO limitations from profile definitions.
- **Study notes:** Best candidate for high-end, non-vendor-specific FL12.2 capability checks.

## `sources/gaming/vkd3d-proton/profiles/setup_profile_environment_maximum_nv.sh`
- **Purpose:** Selects NVIDIA-oriented max profile `VP_D3D12_maximum_nv`.
- **Important symbols/configuration:** `PROFILE_NAME=VP_D3D12_maximum_nv`.
- **Dependencies:** Common setup script.
- **Integration role:** Preset for testing advanced NV-targeted capability envelope.
- **Risks:** Profile can exceed typical stable-driver support; environment mismatch may produce many unsupported results.
- **Study notes:** Useful for forward-looking capability probes, not baseline compatibility.

## `sources/gaming/vkd3d-proton/profiles/setup_profile_environment_maximum_radv.sh`
- **Purpose:** Selects RADV-oriented max profile `VP_D3D12_maximum_radv`.
- **Important symbols/configuration:** `PROFILE_NAME=VP_D3D12_maximum_radv`.
- **Dependencies:** Common setup script.
- **Integration role:** Preset for testing advanced RADV/Mesa-targeted capability envelope.
- **Risks:** May assume bleeding-edge Mesa features; unsupported flags expected on older stacks.
- **Study notes:** Complements `maximum_nv` for vendor-path comparison and divergence analysis.

