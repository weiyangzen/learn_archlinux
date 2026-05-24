# Research: sources/multimedia/libcamera/src/libcamera/proxy/worker/meson.build

Source group: `group-025455-6e9ce15f5511`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/libcamera/proxy/worker/meson.build`

### Purpose
Defines Meson build logic for generating and installing IPA proxy worker executables from Mojom interface definitions. It automates code generation per pipeline and exposes install/runtime path info via configuration.

### Important Symbols / Configuration
- `proxy_install_dir = libcamera_libexecdir`
  - Chooses install location for proxy binaries under libcamera’s libexec path.
- `foreach mojom : ipa_mojoms`
  - Iterates over Mojom metadata entries (expects keys like `name`, `mojom`).
- `custom_target(... '_proxy_worker', ...)`
  - Generates `'{name}_ipa_proxy_worker.cpp'` from Mojom.
  - Uses:
    - `mojom_generator generate -g libcamera`
    - `--bytecode_path` set to `mojom_templates_dir`
    - `--libcamera_generate_proxy_worker`
    - `--libcamera_output_path=@OUTPUT@`
    - input path `'./' + '@INPUT@'`
  - `depends : mojom_templates` ensures template assets are ready.
  - `env : py_build_env` pins Python-side generator environment.
- `executable(mojom['name'] + '_ipa_proxy', worker, ...)`
  - Builds installable proxy executable from generated source.
  - `dependencies : libcamera_private`
- `config_h.set('IPA_PROXY_DIR', '"' + get_option('prefix') / proxy_install_dir + '"')`
  - Emits compile-time macro with absolute install path.
- `summary({ 'IPA_PROXY_DIR': ... }, section : 'Paths')`
  - Surfaces resolved runtime path in Meson summary output.

### Dependencies
- Build inputs: `ipa_mojoms`, `mojom_templates`, `mojom_templates_dir`, `mojom_generator`, `py_build_env`.
- Link/build dependency: `libcamera_private`.
- Meson options/API: `get_option('prefix')`, `custom_target`, `executable`, `config_h`, `summary`.

### Integration Role
This file is the bridge between IPA interface definitions and runnable proxy worker binaries. It ensures each IPA pipeline gets a generated worker source, compiles it into a dedicated executable, installs it to the expected runtime directory, and records that directory in configuration (`IPA_PROXY_DIR`) for runtime lookup.

### Risks / Fragility
- Strong coupling to generator flags/options; upstream generator interface changes can break build.
- Assumes each `ipa_mojoms` entry has valid `name`/`mojom` and produces unique target names.
- Runtime failures possible if install path (`IPA_PROXY_DIR`) and deployment layout diverge.
- Relative input form `'./' + '@INPUT@'` can be sensitive to build working-directory expectations.
- Missing or mismatched Python build env/template bytecode path can cause non-obvious generation errors.

### Study Notes
- Trace where `ipa_mojoms` is assembled to understand full pipeline coverage.
- Check consumers of `IPA_PROXY_DIR` in runtime code to confirm path resolution behavior.
- Compare with other libcamera Meson subdirs to see how generated code targets are standardized.
- Verify packaging/install scripts preserve `libexec` placement expected by this build logic.

