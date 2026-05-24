# Research: sources/graphics/vulkan-headers/.github/workflows/ci.yml

Source group: `group-021884-dad8a0d69ca3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-headers/.github/workflows/ci.yml`

### Purpose
Defines GitHub Actions CI for Vulkan-Headers: configure/build/install/test across major OS/toolchain combos, plus license compliance (`reuse`).

### Important Symbols / Configuration
- Workflow triggers: `on: push` and `on: pull_request`.
- Global env: `CMAKE_GENERATOR: Ninja`.
- Permissions: `contents: read` (minimal repo read scope).
- PR guard used on most jobs:  
  `if: github.event_name != 'pull_request' || head.repo.full_name != base.repo.full_name`  
  (runs on non-PR events and on fork PRs; skips same-repo PRs).
- Build flags consistently enabled:
  - `VULKAN_HEADERS_ENABLE_TESTS=ON`
  - `VULKAN_HEADERS_ENABLE_INSTALL=ON`
- Matrix coverage:
  - `cmake-unix`: `ubuntu-latest`, `macos-latest` x CMake `3.22.1` and `latest`
  - `cmake-windows`: `windows-latest` x same CMake versions
  - `windows_clang`: `windows-2022` with `clang`, `clang-cl`
- Disabled jobs (`if: false`):
  - `cmake-unix-modules`
  - `cmake-windows-modules`

### Dependencies
- GitHub Actions:
  - `actions/checkout@v6`
  - `lukka/get-cmake@latest`
  - `ilammy/msvc-dev-cmd@v1`
  - `fsfe/reuse-action@v6`
- Tooling/runtime assumptions:
  - CMake + Ninja
  - MSVC environment setup even in non-MSVC/Unix contexts (invoked broadly)
  - CTest for test execution

### Integration Role
Acts as the repository’s primary gate for:
- Cross-platform build correctness
- Install target validity (`cmake --install`)
- Test pass/fail signaling (`ctest --output-on-failure`)
- SPDX/REUSE license metadata compliance

### Risks / Gaps
- Same-repo PRs are skipped by the `if` condition on most jobs; potential CI blind spot before merge.
- `@latest` action/CMake pins reduce reproducibility and can introduce sudden CI breakage.
- Disabled module jobs suggest untested or deferred module-path coverage.
- `msvc-dev-cmd` on Unix jobs may be unnecessary/no-op noise.

### Study Notes
- This file encodes policy decisions as much as build steps (especially PR filtering).
- Consistent configure/build/install/test sequence makes it easy to map failures to pipeline stage.
- If investigating CI misses, first inspect the `if` guard behavior and disabled module jobs.

