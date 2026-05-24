# Research: sources/virtualization-containers/qemu/ui/vnc-enc-hextile-template.h

Source group: `group-037008-2b79fde5ffb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/ui/trace-events`
- **Purpose:** Declares UI tracepoints (console, GTK/GL, VNC, input, SPICE, keymaps, clipboard, vdagent, DBus, EGL) used by QEMU’s tracing backend.
- **Important symbols/config:** Hundreds of `trace_*` event specs; syntax follows `docs/devel/tracing.rst`; event coverage includes auth flows, protocol errors, throttling, pixel format negotiation, and clipboard serial logic.
- **Dependencies:** QEMU trace generation pipeline (`trace/trace-ui.h`), corresponding C call sites in UI modules.
- **Integration role:** Central observability contract for UI/runtime behavior and debugging of remote display/input paths.
- **Risks/study notes:** Event/schema drift can silently reduce observability; pointer-heavy logs may expose sensitive runtime details in debug traces; verify hot-path trace cost in high-frequency VNC/input paths.

### `sources/virtualization-containers/qemu/ui/trace.h`
- **Purpose:** UI-local trace include shim.
- **Important symbols/config:** `#include "trace/trace-ui.h"` only.
- **Dependencies:** Generated header from `trace-events`.
- **Integration role:** Single include point for UI C files to call `trace_*`.
- **Risks/study notes:** Build breakages if trace generation ordering/config is wrong.

### `sources/virtualization-containers/qemu/ui/udmabuf.c`
- **Purpose:** Lazy-open helper for `/dev/udmabuf`, returning a cached fd.
- **Important symbols/config:** `udmabuf_fd()`, static `first`/`udmabuf`; `warn_report` on open failure.
- **Dependencies:** host device node `/dev/udmabuf`, libc `open`, QEMU error reporting.
- **Integration role:** Utility for UI/scanout paths that need udmabuf-backed sharing.
- **Risks/study notes:** No retry after first failure/success state; static non-atomic initialization assumptions; fd lifecycle/close handling is external.

### `sources/virtualization-containers/qemu/ui/ui-hmp-cmds.c`
- **Purpose:** Human Monitor Protocol handlers for UI operations and display auth/admin.
- **Important symbols/config:** `hmp_mouse_move/button/set`, `hmp_info_mice`, `hmp_info_vnc`, `hmp_info_spice`, `hmp_set_password`, `hmp_expire_password`, `hmp_change_vnc`, `hmp_sendkey`, `hmp_screendump`, `hmp_client_migrate_info`; `CONFIG_VNC/SPICE/PIXMAN` gates.
- **Dependencies:** QMP UI commands (`qapi-commands-ui`), monitor infra, input subsystem, VNC/SPICE query APIs.
- **Integration role:** CLI/operator-facing bridge to QMP/UI internals.
- **Risks/study notes:** Some numeric parsing is permissive (`strtol` without strict validation); global `mouse_button_state` is shared mutable state; behavior varies by compile-time feature flags.

### `sources/virtualization-containers/qemu/ui/ui-qmp-cmds.c`
- **Purpose:** QMP implementations for UI password/auth/client-add/reload/update/migration/screendump operations.
- **Important symbols/config:** `qmp_set_password`, `qmp_expire_password`, `qmp_add_client_{spice,vnc,dbus_display}`, `qmp_display_reload`, `qmp_display_update`, `qmp_client_migrate_info`, `qmp_screendump`; `CONFIG_VNC/DBUS_DISPLAY/PIXMAN/PNG`.
- **Dependencies:** VNC/SPICE/DBus-display backends, QIO file channels, pixman, optional libpng.
- **Integration role:** Machine/API surface consumed by management layers and HMP wrappers.
- **Risks/study notes:** Screendump comments explicitly allow possible frame inconsistency during coroutine yield; protocol-specific constraints (e.g., VNC `connected=keep`) are enforced here.

### `sources/virtualization-containers/qemu/ui/util.c`
- **Purpose:** Builds PCI device address strings for consoles.
- **Important symbols/config:** `append_pci_address()` recursive path builder; `qemu_console_fill_device_address()` emits `pci/0000/...`.
- **Dependencies:** QOM device links, PCI bus/device helpers, console objects.
- **Integration role:** Provides stable device path metadata for display/management reporting.
- **Risks/study notes:** Buffer-size failures propagate as user-visible errors; only works for PCI display devices; recursive depth tied to bridge hierarchy.

### `sources/virtualization-containers/qemu/ui/vdagent.c`
- **Purpose:** Implements `chardev-qemu-vdagent` backend (SPICE vdagent protocol) for mouse sync, clipboard sync, and migration state.
- **Important symbols/config:** `VDAgentChardev` state machine; capability/message/type name tables; chunk framing (`VDIChunkHeader`), buffer cap `VDAGENT_BUFFER_LIMIT`; clipboard serial handling; VMState descriptors (`vmstate_vdagent`).
- **Dependencies:** chardev core, input, clipboard subsystem, migration VMState, `spice/vd_agent.h`, tracing.
- **Integration role:** Host-side agent endpoint connecting guest vdagent features to QEMU UI/input/clipboard services.
- **Risks/study notes:** Complex chunk reassembly and clipboard ownership logic is correctness-sensitive; explicitly unsupported on big-endian; migration compatibility handled via `x-migration-blocked` compat property.

### `sources/virtualization-containers/qemu/ui/vgafont.c`
- **Purpose:** Static 8x16 VGA font bitmap table.
- **Important symbols/config:** `const uint8_t vgafont16[256 * 16]`.
- **Dependencies:** `vgafont.h`.
- **Integration role:** Glyph source for text-mode rendering paths.
- **Risks/study notes:** Data-only asset; charset is fixed; edits are brittle and should be generated/validated, not hand-modified.

### `sources/virtualization-containers/qemu/ui/vgafont.h`
- **Purpose:** Public declaration for VGA font constants.
- **Important symbols/config:** `FONT_WIDTH 8`, `FONT_HEIGHT 16`, `extern vgafont16`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Shared interface for consumers of the built-in font table.
- **Risks/study notes:** Compile-time assumptions lock renderer to 8x16 glyph geometry.

### `sources/virtualization-containers/qemu/ui/vnc-auth-sasl.c`
- **Purpose:** VNC SASL authentication handshake and SASL-wrapped I/O read/write paths.
- **Important symbols/config:** `vnc_sasl_server_init`, `start_auth_sasl`, `protocol_client_auth_sasl_*`, `vnc_client_{read,write}_sasl`, ACL check via `qauthz_is_allowed_by_id`; `SASL_DATA_MAX_LEN` cap.
- **Dependencies:** libsasl2, VNC core state machine, TLS session metadata (for external SSF), authz framework, tracing.
- **Integration role:** Provides SASL auth method (plain TCP or VeNCrypt+TLS subauth) and optional SSF encryption layer.
- **Risks/study notes:** Auth flow is stateful and failure-path heavy; size caps mitigate DoS; correctness depends on strict framing/NUL-padding checks and mech selection parsing.

### `sources/virtualization-containers/qemu/ui/vnc-auth-sasl.h`
- **Purpose:** SASL auth data structures and API for VNC module.
- **Important symbols/config:** `VncStateSASL` (conn, SSF state, encoded buffering, identity/mechlist), `VncDisplaySASL` (authz object/id), function prototypes.
- **Dependencies:** `<sasl/sasl.h>`, authz base types.
- **Integration role:** Shared contract between VNC core and SASL implementation.
- **Risks/study notes:** Buffering fields (`encoded*`, `waitWriteSSF`) are subtle and directly affect output pipeline transitions.

### `sources/virtualization-containers/qemu/ui/vnc-auth-vencrypt.c`
- **Purpose:** VeNCrypt negotiation and TLS setup before delegating to sub-auth (none/VNC/SASL).
- **Important symbols/config:** `start_auth_vencrypt`, `protocol_client_vencrypt_init/auth`, `vnc_tls_handshake_done`, `start_auth_vencrypt_subauth`; `CONFIG_VNC_SASL`-guarded SASL paths.
- **Dependencies:** VNC core, QIO TLS, main-loop watchers, trace events.
- **Integration role:** Auth dispatcher for VNC secure modes and transport wrapping.
- **Risks/study notes:** Async handshake + channel replacement (`vs->ioc`) is lifecycle-sensitive; only configured subauth is advertised/accepted.

### `sources/virtualization-containers/qemu/ui/vnc-auth-vencrypt.h`
- **Purpose:** VeNCrypt auth entry-point declaration.
- **Important symbols/config:** `start_auth_vencrypt(VncState *vs)`.
- **Dependencies:** `VncState` definition from VNC headers.
- **Integration role:** Interface boundary for VNC auth routing.
- **Risks/study notes:** Minimal header; correctness lives in caller sequencing.

### `sources/virtualization-containers/qemu/ui/vnc-clipboard.c`
- **Purpose:** VNC clipboard integration (classic cut-text + extended compressed clipboard protocol).
- **Important symbols/config:** `inflate_buffer/deflate_buffer`, `vnc_clipboard_send/provide/request/update_info`, `vnc_client_cut_text_ext`, `vnc_server_cut_text_caps`; extension flags (`VNC_CLIPBOARD_*`).
- **Dependencies:** zlib, VNC I/O/locking, QEMU clipboard peer API.
- **Integration role:** Bridges remote VNC client clipboard events to global clipboard ownership/data model.
- **Risks/study notes:** Compression buffer growth capped to 1 MiB; extension message parsing must remain strict to avoid malformed-length issues; only text clipboard type currently mapped.

### `sources/virtualization-containers/qemu/ui/vnc-enc-hextile-template.h`
- **Purpose:** Macro template generating hextile tile encoders per pixel format (native/generic).
- **Important symbols/config:** `send_hextile_tile_<variant>`, color counting (`n_colors`), hextile flags/subrect packing, fallback to raw tile.
- **Dependencies:** `VncState` pixel writers, server framebuffer accessors, `hextile_enc_cord`.
- **Integration role:** Core algorithmic unit for VNC hextile encoding performance.
- **Risks/study notes:** Macro-generated code is hard to audit; correctness depends on byte-per-pixel assumptions and subtile packing bounds.

### `sources/virtualization-containers/qemu/ui/vnc-enc-hextile.c`
- **Purpose:** Instantiates hextile template for 32bpp and wires encoder into VNC update path.
- **Important symbols/config:** `hextile_enc_cord`, `vnc_hextile_send_framebuffer_update`, `vnc_hextile_set_pixel_conversion`.
- **Dependencies:** VNC core, generated template variants.
- **Integration role:** Runtime selection of hextile tile sender and 16x16 tiling loop for framebuffer updates.
- **Risks/study notes:** Current switches only handle 32-bit server FB variants here; unsupported formats rely on broader VNC format-selection guarantees.

