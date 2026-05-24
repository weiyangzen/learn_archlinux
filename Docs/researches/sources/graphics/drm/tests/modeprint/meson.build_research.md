# Research: sources/graphics/drm/tests/modeprint/meson.build

Source group: `group-020537-cb5824cc26aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/drm/tests/modeprint/meson.build`

**Purpose**
- Defines the `modeprint` test executable build target for DRM mode-setting introspection.

**Important symbols/configuration**
- `modeprint = executable(...)`: builds from `modeprint.c`.
- `c_args : libdrm_c_args`: reuses project-level libdrm compile flags.
- `include_directories : [inc_root, inc_tests, inc_drm]`: pulls shared headers from root/tests/DRM include scopes.
- `link_with : [libdrm, libutil]`: links core DRM library plus project utility library.
- `dependencies : dep_threads`: requires thread dependency object (from top-level Meson config).
- `install : with_install_tests`: install controlled by global test-install toggle.

**Dependencies**
- Internal Meson vars: `libdrm_c_args`, `inc_root`, `inc_tests`, `inc_drm`, `libdrm`, `libutil`, `dep_threads`, `with_install_tests`.
- External: libdrm and pthread-capable environment.

**Integration role**
- Registers this tool as part of DRM test utilities; build behavior is inherited from shared project config rather than local overrides.

**Risks**
- Build breaks if any shared Meson variable is renamed or not defined in parent scope.
- Thread dependency is declared even though `modeprint.c` appears single-threaded; may be historical/standardized linkage.

**Study notes**
- Useful template for other small test binaries in this tree: single-source target + shared include/link settings.
- Check parent `meson.build` for where `with_install_tests` and `dep_threads` are set to understand packaging behavior.

---

## `sources/graphics/drm/tests/modeprint/modeprint.c`

**Purpose**
- CLI test tool that opens a DRM device by module name and dumps KMS resources: connectors, modes, properties, encoders, CRTCs, and framebuffers.

**Important symbols/configuration**
- Global option flags: `current`, `connectors`, `full_props`, `edid`, `modes`, `full_modes`, `encoders`, `crtcs`, `fbs`, `module_name`.
- Core functions:
- `args(...)`: parses flags (`-fb`, `-crtcs`, `-cons`, `-modes`, `-full`, `-props`, `-edids`, `-encoders`, `-v`, `-current`) and default behavior.
- `printRes(...)`: top-level resource dump dispatcher.
- `printConnector(...)`, `printEncoder(...)`, `printCrtc(...)`, `printFrameBuffer(...)`: per-object printers.
- `printProperty(...)`: decodes DRM properties, including blob fetch via `drmModeGetPropertyBlob`.
- `printMode(...)`: compact vs verbose mode timing printout.
- `main(...)`: validates args, opens DRM node via `drmOpen`, fetches resources via `drmModeGetResources`, prints, frees.

**Dependencies**
- libdrm APIs: `drmOpen`, `drmClose`, `drmModeGetResources`, `drmModeGetConnector*`, `drmModeGetProperty`, `drmModeGetPropertyBlob`, and free functions.
- Internal helpers: `util_lookup_connector_status_name`, `util_lookup_encoder_type_name` from project `util/*` headers.
- Standard C runtime headers and `PRIu64` formatting from `<inttypes.h>`.

**Integration role**
- Acts as a diagnostic/validation utility in the test suite for inspecting kernel DRM/KMS state from userspace.
- Useful during driver bring-up, connector debugging, and mode/property introspection.

**Risks**
- `edid` flag is parsed and default-enabled but never used in output logic; indicates incomplete or stale feature path.
- No usage/help text beyond missing module-name message; invalid flags are silently ignored.
- `printProperty` reads first 4 bytes of blob data as `uint32_t` without checking blob length/alignment.
- `printCrtc` prints address of `crtc->mode` pointer rather than mode content, reducing usefulness.
- `module_name = argv[1]` assumes positional module argument and all options start at `argv[2]`.

**Study notes**
- This is a legacy-style libdrm “mode dump” utility with direct API calls and explicit object lifetimes.
- Good reference for DRM object traversal order: resources -> ids -> fetch object -> print -> free.
- If extending, add real `-edids` handling by locating connector EDID property blob and decoding safely.

