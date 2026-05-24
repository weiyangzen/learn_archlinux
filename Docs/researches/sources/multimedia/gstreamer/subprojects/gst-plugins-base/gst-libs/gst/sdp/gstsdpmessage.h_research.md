# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/sdp/gstsdpmessage.h

Source group: `group-024774-aa8e194a62ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/sdp/gstsdpmessage.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/sdp/gstsdpmessage.h)
- **Purpose:** Public C API for constructing, parsing, mutating, and serializing SDP session/media descriptions in GStreamer (`gst-sdp` library surface).
- **Important symbols/configuration:**  
  - Core structs: `GstSDPMessage`, `GstSDPMedia`, `GstSDPOrigin`, `GstSDPConnection`, `GstSDPBandwidth`, `GstSDPTime`, `GstSDPZone`, `GstSDPKey`, `GstSDPAttribute`.  
  - API export macro usage via `GST_SDP_API` on all public functions.  
  - Bandwidth constants: `GST_SDP_BWTYPE_CT/AS/RS/RR/TIAS` and extension prefix `X-`.  
  - Lifecycle APIs (`new/init/uninit/free/copy`) plus parse/format (`parse_buffer`, `as_text`, `new_from_text`, URI helpers).  
  - Utility/interop APIs: caps conversion (`*_attributes_to_caps`, `get_caps_from_media`, `set_media_from_caps`), MIKEY keymgmt parse/build, `G_DEFINE_AUTOPTR_CLEANUP_FUNC`.
- **Dependencies:** `glib` (`GArray`, `gchar`, `gboolean`), `gst/gst.h` (`GstCaps`, `GstStructure`), local `gstmikey.h`, umbrella include `<gst/sdp/sdp.h>`.
- **Integration role:** Acts as the main ABI contract consumed by RTP/RTSP/WebRTC-adjacent components and bindings; maps SDP line types (`v/o/s/i/u/e/p/c/b/t/r/z/k/a/m`) to structured getters/setters.
- **Risks:**  
  - Ownership/memory discipline is critical (many heap strings and `GArray` containers).  
  - Index-based mutation APIs can fail on bounds/order misuse.  
  - Parser-facing APIs handle untrusted SDP text/URI, so robustness depends on `.c` validation paths.  
  - Key-related APIs (`k=`, MIKEY) expose sensitive material handling concerns.
- **Study notes:** Verify in implementation how deep copies are done for nested arrays, how parse errors map to `GstSDPResult`, and whether caps/attribute conversion drops unknown/duplicate fields.

### FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/sdp/meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/sdp/meson.build)
- **Purpose:** Meson build recipe for the `gstreamer-sdp-1.0` library (`gstsdp`), headers install, pkg-config metadata, and optional GIR generation.
- **Important symbols/configuration:**  
  - Public headers list includes `sdp.h`, `sdp-prelude.h`, `gstsdp.h`, `gstmikey.h`, `gstsdpmessage.h`.  
  - Library compile flags include `-DBUILDING_GST_SDP` and `-DG_LOG_DOMAIN="GStreamer-SDP"`.  
  - `pkg_name = 'gstreamer-sdp-1.0'`; overrides dependency via `meson.override_dependency`.  
  - GIR namespace config: `GstSdp`, identifier/symbol prefixes `Gst`/`gst`, C include `gst/sdp/sdp.h`.
- **Dependencies:** `rtp_dep`, `gst_dep`, `gio_dep`, `pbutils_dep`; link target `gstsdp` exported through `declare_dependency`.
- **Integration role:** Defines how the SDP API is built and consumed by other subprojects (direct Meson dependency, pkg-config, optional introspection for language bindings).
- **Risks:**  
  - GIR only generated when `build_gir` and non-static build; binding availability differs by build mode.  
  - Public ABI exposure tied to installed headers and `GST_SDP_API` visibility assumptions.  
  - Dependency drift in `sdp_deps` can silently alter transitive link/runtime requirements.
- **Study notes:** Check top-level Meson options for `build_gir/static_build`, and confirm `pkgconfig.generate` exports expected link flags for downstream consumers.

### FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/sdp/sdp-prelude.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/sdp/sdp-prelude.h)
- **Purpose:** Minimal prelude header centralizing symbol visibility macros for the SDP library.
- **Important symbols/configuration:**  
  - `GST_SDP_API` resolves to `GST_API_EXPORT` when `BUILDING_GST_SDP` is set, else `GST_API_IMPORT`.
- **Dependencies:** Includes `<gst/gst.h>` for base API export/import macros.
- **Integration role:** Included by public SDP headers to keep ABI export/import behavior consistent across library build vs consumer build.
- **Risks:** Misconfigured `BUILDING_GST_SDP` can cause wrong symbol visibility/import semantics on shared-library platforms.
- **Study notes:** Confirm build system always defines `BUILDING_GST_SDP` for internal compilation (it does in this Meson file), and that no public header bypasses this prelude.

### FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/sdp/sdp.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/sdp/sdp.h)
- **Purpose:** Umbrella include for the full SDP API surface.
- **Important symbols/configuration:**  
  - Includes `sdp-prelude.h` first, then `gstsdp.h`, `gstsdpmessage.h`, `gstmikey.h`.
- **Dependencies:** Depends on those three module headers; acts as single entry point for users.
- **Integration role:** Simplifies consumer code (`#include <gst/sdp/sdp.h>`) and ensures consistent include order/visibility setup.
- **Risks:** Any cyclic or order-sensitive declarations in included headers would surface here first; umbrella headers can broaden compile dependencies.
- **Study notes:** Review `gstsdp.h` content to understand what non-message SDP helpers are exposed alongside message/media and MIKEY APIs.

