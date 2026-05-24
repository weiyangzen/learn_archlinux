# Research: sources/virtualization-containers/libvirt/tools/wireshark/src/libvirt/meson.build

Source group: `group-032297-bd4c822f9201`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tools/wireshark/src/libvirt/meson.build`

### Purpose
Defines a Meson `custom_target` named `wireshark_protocol` that generates protocol-related headers for the libvirt Wireshark tooling from libvirt RPC/XDR source definitions.

### Important symbols / configuration
- `custom_target('protocol.h', ...)`
  - Target label is `'protocol.h'` (Meson target name).
- `input`
  - Pulls `.x` protocol specs from libvirt source tree:
    - `src/remote/remote_protocol.x`
    - `src/remote/qemu_protocol.x`
    - `src/remote/lxc_protocol.x`
    - `src/rpc/virkeepaliveprotocol.x`
- `output`
  - Generated headers:
    - `protocol.h`
    - `remote.h`
    - `qemu.h`
    - `lxc.h`
    - `keepalive.h`
- `command`
  - Runs `genxdrstup_prog` with:
    - `meson.project_version()`
    - `meson.current_build_dir()`
    - `@INPUT@` (all listed protocol specs)

### Dependencies
- Build-time tool: `genxdrstup_prog` must be defined elsewhere in the build.
- Source dependency on the listed `.x` files under libvirt core source.
- Meson helpers: `meson.project_source_root()`, `meson.current_build_dir()`, `meson.project_version()`.

### Integration role
This target bridges libvirt protocol definitions into generated C headers consumed by the Wireshark-side libvirt code. It keeps dissector-facing protocol structures aligned with libvirt protocol schema changes by regenerating headers during build.

### Risks / fragility
- If any `.x` file path changes upstream, generation breaks.
- If `genxdrstup_prog` behavior changes or is unavailable, all protocol headers fail to generate.
- Mixed multi-output target means one generation failure blocks all derived headers.
- Version argument (`meson.project_version()`) suggests output may vary by project version; reproducibility depends on stable generator behavior.

### Study notes
- Trace where `genxdrstup_prog` is declared to understand toolchain assumptions.
- Locate consumers of generated `remote.h/qemu.h/lxc.h/keepalive.h` to map compile-time coupling.
- Compare generated-header strategy with other libvirt subprojects for consistency and update risk.

