# Research: sources/virtualization-containers/qemu/ui/vnc-enc-zywrle-template.c

Source group: `group-037009-ca1ae7395642`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/ui/vnc-enc-tight.c`
- **Purpose:** Main Tight/TightPNG encoder for VNC rectangles; chooses subencoding (`fill`, `palette`, `mono`, `gradient`, `jpeg`, `png`, raw+zlib) per-rectangle.
- **Important symbols/config:** `tight_conf[]` (compression/threshold tuning), `tight_jpeg_conf[]` (adaptive JPEG policy), `tight_png_conf[]`; entry points `vnc_tight_send_framebuffer_update()` and `vnc_tight_png_send_framebuffer_update()`.
- **Dependencies:** `vnc.h` framebuffer/output helpers, `vnc-palette.*`, zlib (`deflate*`), optional libjpeg (`CONFIG_VNC_JPEG`), optional libpng (`CONFIG_PNG`), pixman line buffers, thread-exit notifier (`qemu_thread_atexit_add`).
- **Integration role:** Sits on VNC worker encoding path; `vnc_raw_send_framebuffer_update()` first materializes client-format pixels into a temporary buffer, then Tight logic repackages and writes protocol payload to `vs->output`.
- **Risks:** Several `/* FIXME */` endian paths hardcode `endian = 0` in smoothness detection/gradient filters; error handling is mostly booleanized (`bytes >= 0`) and can hide partial failures; recursive split path in solid-area detection is complex and sensitive to off-by-one/corner rectangles.
- **Study notes:** Trace rectangle decision flow: `tight_send_framebuffer_update` -> `find_large_solid_color_rect` -> `send_sub_rect(_jpeg/_nojpeg)`; verify behavior on big-endian clients and 16bpp/24-bit packed modes; compare quality/compression outcomes by `tight_conf` level.

### FILE: `sources/virtualization-containers/qemu/ui/vnc-enc-tight.h`
- **Purpose:** Tight protocol constants + wire-format documentation used by encoder implementation.
- **Important symbols/config:** control-byte flags (`VNC_TIGHT_EXPLICIT_FILTER`, `VNC_TIGHT_FILL/JPEG/PNG`), filter IDs, split/size thresholds (`VNC_TIGHT_MIN_SPLIT_RECT_SIZE`, `VNC_TIGHT_MAX_SPLIT_TILE_SIZE`, JPEG/smooth-detect limits).
- **Dependencies:** Consumed by `vnc-enc-tight.c`; protocol notes align with RFB Tight spec semantics.
- **Integration role:** Defines encoder behavior limits and protocol opcodes shared across Tight code paths.
- **Risks:** Constants are performance/quality-sensitive; changes can affect interoperability or payload efficiency.
- **Study notes:** Use as reference when decoding control-byte construction in `vnc-enc-tight.c`.

### FILE: `sources/virtualization-containers/qemu/ui/vnc-enc-zlib.c`
- **Purpose:** Implements classic VNC ZLIB encoding (single compressed raw rectangle stream).
- **Important symbols/config:** `vnc_zlib_zalloc/zfree` custom aligned allocators; `vnc_zlib_send_framebuffer_update()` writes placeholder size, compresses raw payload, patches actual length.
- **Dependencies:** `vnc.h` raw encoder/output buffer, zlib stream APIs, `trace.h`.
- **Integration role:** Alternative encoder selected by client/server negotiation; simpler than Tight/ZRLE.
- **Risks:** Compression level tied to `worker->tight.compression` (cross-encoder coupling); stream state keyed by `zstream->opaque == vs`, so lifecycle correctness depends on clear/reset paths.
- **Study notes:** Compare with Tight `tight_compress_data()` for shared behaviors and divergence in error handling.

### FILE: `sources/virtualization-containers/qemu/ui/vnc-enc-zrle.c`
- **Purpose:** Implements ZRLE/ZYWRLE rectangle encoding orchestration (tile encode + zlib payload).
- **Important symbols/config:** `bits_per_packed_pixel[]`; macro-instantiated encoders from `vnc-enc-zrle.c.inc`; `zrle_send_framebuffer_update()` selects bpp/endian/compact-24 variant and optional ZYWRLE level.
- **Dependencies:** zlib, palette logic, raw framebuffer conversion, generated encode functions, `vnc_zlib_zalloc/zfree`.
- **Integration role:** High-compression encoder path using 64x64 tiles and per-tile method choice.
- **Risks:** `zrle_compress_data()` can return `-1`, but caller stores result in `size_t` and still writes length field; potential failure propagation bug. Many format branches increase test matrix.
- **Study notes:** Validate error path handling first; then inspect 24-bit compact-selection predicates (`fits_in_ls3bytes`/`fits_in_ms3bytes`).

### FILE: `sources/virtualization-containers/qemu/ui/vnc-enc-zrle.c.inc`
- **Purpose:** Template that generates concrete ZRLE encoder functions for multiple bpp/endian/24-bit compact variants.
- **Important symbols/config:** macro-generated names (`ZRLE_ENCODE*`), tile encode core `ZRLE_ENCODE_TILE()`, per-tile strategy chooser via `zrle_choose_palette_rle()`.
- **Dependencies:** inclusion-time macros from `vnc-enc-zrle.c`, palette API, optional ZYWRLE transform include for non-8bpp.
- **Integration role:** Core algorithm engine; parent `.c` just selects appropriate generated specialization.
- **Risks:** Heavy macro metaprogramming makes debugging hard; sentinel write `*end = ~*(end-1)` requires caller’s “one extra pixel” guarantee.
- **Study notes:** Read one instantiated path end-to-end (e.g., `32le`) to understand encoded tile byte layout.

### FILE: `sources/virtualization-containers/qemu/ui/vnc-enc-zywrle-template.c`
- **Purpose:** ZYWRLE wavelet-analysis/packing template used by ZRLE non-8bpp variants for lossy transform preconditioning.
- **Important symbols/config:** `ZYWRLE_ANALYZE` generation, RGB->YUV reversible transform, wavelet call chain (`wavelet`, `ZYWRLE_PACK_COEFF` macros).
- **Dependencies:** `vnc-enc-zywrle.h` macros/tables, bpp/endian macros from including context, `qemu/osdep.h`.
- **Integration role:** Invoked from ZRLE raw path when `zywrle_level > 0`; then tile gets re-encoded via normal ZRLE logic.
- **Risks:** Template has dense pointer/macro arithmetic; correctness depends on alignment/scanline assumptions and paired macro contracts.
- **Study notes:** Track `zywrle_calc_size()` truncation behavior and how unaligned remainder is preserved via `ZYWRLE_LOAD_UNALIGN`/`SAVE_UNALIGN`.

### FILE: `sources/virtualization-containers/qemu/ui/vnc-enc-zywrle.h`
- **Purpose:** ZYWRLE math/tables and macro primitives: quantization filters, pixel load/save for 15/16/32bpp, Haar-like wavelet helpers.
- **Important symbols/config:** `zywrle_param` tables (two modes via `ZYWRLE_QUANTIZE`), `harr`, `wavelet_level`, `filter_wavelet_square`, RGB/YUV coefficient transfer macros.
- **Dependencies:** Consumed by `vnc-enc-zywrle-template.c`; relies on include-time endian/bpp macro values.
- **Integration role:** Provides transform internals behind ZYWRLE preprocessing.
- **Risks:** Large static tables and bit-level transforms are difficult to validate manually; signed 8-bit arithmetic behavior is subtle.
- **Study notes:** Focus on mask constants (`ZYWRLE_YMASK*`, `ZYWRLE_UVMASK*`) and quantization mode selection impact on quality/artifacts.

### FILE: `sources/virtualization-containers/qemu/ui/vnc-jobs.c`
- **Purpose:** Async VNC encoding job queue and worker thread that encodes rectangles off the main thread.
- **Important symbols/config:** `VncJobQueue` (`cond`, `mutex`, `jobs`, `exit`), APIs `vnc_job_new/add_rect/push`, worker loop `vnc_worker_thread_loop`, buffer handoff via `jobs_buffer`.
- **Dependencies:** QEMU threading (`QemuThread/Mutex/Cond`), VNC encode entry `vnc_send_framebuffer_update`, output/display locks from `vnc-jobs.h`.
- **Integration role:** Decouples framebuffer update production from network I/O path; worker emits encoded framebuffer-update messages then schedules BH to flush.
- **Risks:** Multi-lock ordering is delicate (queue/display/output); `QLIST_INSERT_HEAD` reverses rectangle insertion order; relies on `ioc` checks for disconnect races.
- **Study notes:** Review lock ordering comments versus actual paths; test with rapid connect/disconnect and concurrent display updates.

### FILE: `sources/virtualization-containers/qemu/ui/vnc-jobs.h`
- **Purpose:** Job API declarations plus inline lock helpers for display/output mutexes.
- **Important symbols/config:** job lifecycle functions, `vnc_start_worker_thread`/`vnc_stop_worker_thread`, inline `vnc_trylock_display`, `vnc_lock_output`, etc.
- **Dependencies:** `VncState`/`VncDisplay` definitions from broader VNC headers.
- **Integration role:** Shared interface between VNC core and async job worker implementation.
- **Risks:** Lock helpers are thin wrappers; misuse in callers can still deadlock.
- **Study notes:** Treat as concurrency contract surface for VNC update pipeline.

### FILE: `sources/virtualization-containers/qemu/ui/vnc-palette.c`
- **Purpose:** Small fixed-capacity palette/hash utility used by Tight/ZRLE color reduction logic.
- **Important symbols/config:** hash table size 256, pooled entries, `palette_put/idx/iter/color/fill`.
- **Dependencies:** `vnc-palette.h`, QEMU QLIST.
- **Integration role:** Enables fast color counting/index mapping for palette and mono subencodings.
- **Risks:** `palette_color()` and `palette_iter()` are O(hash buckets + entries); acceptable for max 256 colors but still order-nondeterministic unless indexing is respected.
- **Study notes:** Validate that all callers using iteration either write by `idx` or are order-insensitive.

### FILE: `sources/virtualization-containers/qemu/ui/vnc-palette.h`
- **Purpose:** Palette data structures/constants and API declarations.
- **Important symbols/config:** `VNC_PALETTE_HASH_SIZE`/`MAX_SIZE` (256), `VncPaletteEntry`, `VncPalette` pool+hash layout.
- **Dependencies:** `qemu/queue.h`.
- **Integration role:** Shared utility contract for Tight/ZRLE encoders.
- **Risks:** Struct is fixed-size stack-friendly but assumes max 256-color workflows.
- **Study notes:** Cross-reference with Tight `tight_fill_palette*` and ZRLE `palette_init(...,256,...)`.

### FILE: `sources/virtualization-containers/qemu/ui/vnc-stubs.c`
- **Purpose:** Stub implementations for VNC password APIs in builds/configurations where real VNC support path is absent.
- **Important symbols/config:** `vnc_display_password`, `vnc_display_pw_expire` both call `g_assert_not_reached()`.
- **Dependencies:** `ui/console.h`, `qapi/error.h`, GLib assert.
- **Integration role:** Link-time placeholders preventing unresolved symbols.
- **Risks:** Any runtime call is fatal by design.
- **Study notes:** Confirm build system selects this file only for non-VNC or stub targets.

### FILE: `sources/virtualization-containers/qemu/ui/vnc-system.c`
- **Purpose:** Bridges VNC client-triggered control actions to QEMU system actions.
- **Important symbols/config:** `vnc_action_shutdown()` -> `qemu_system_powerdown_request()`, `vnc_action_reset()` -> `qemu_system_reset_request(...)`.
- **Dependencies:** `ui/vnc.h`, `system/runstate.h`.
- **Integration role:** Hook layer between VNC protocol actions and VM lifecycle controls.
- **Risks:** Security/authorization depends on higher-level VNC permission checks (not in this file).
- **Study notes:** Inspect caller paths for when these actions are exposed/enabled.

### FILE: `sources/virtualization-containers/qemu/ui/vnc-ws.c`
- **Purpose:** WebSocket and optional TLS handshake orchestration for VNC-over-WebSocket connections.
- **Important symbols/config:** `vncws_handshake_io`, `vncws_tls_handshake_io`, async callbacks `*_handshake_done`; channel wrapping (`qio_channel_websock_new_server`, `qio_channel_tls_new_server`).
- **Dependencies:** QIO channel stack, VNC error/protocol start functions, GLib event watches.
- **Integration role:** Pre-protocol transport negotiation layer; on success transitions to `vnc_start_protocol()` and normal `vnc_client_io`.
- **Risks:** Watch/tag lifecycle must stay consistent when replacing `vs->ioc`; handshake failure paths correctly call `vnc_client_error`, but race-prone if external disconnect happens mid-handshake.
- **Study notes:** Verify state transitions for plain WS, WS+TLS, and failure events (`G_IO_HUP|G_IO_ERR`).

### FILE: `sources/virtualization-containers/qemu/ui/vnc-ws.h`
- **Purpose:** Public declarations for WebSocket/TLS handshake I/O callbacks.
- **Important symbols/config:** prototypes for `vncws_tls_handshake_io` and `vncws_handshake_io`.
- **Dependencies:** Used by VNC server setup code to register I/O watches.
- **Integration role:** Header boundary for VNC transport handshake module.
- **Risks:** Minimal; correctness depends on caller-provided `VncState` lifecycle.
- **Study notes:** Pair with `vnc-ws.c` for callback flow understanding.

