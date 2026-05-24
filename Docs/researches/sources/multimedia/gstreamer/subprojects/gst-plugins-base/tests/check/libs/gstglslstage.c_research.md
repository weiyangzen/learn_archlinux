# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/gstglslstage.c

Source group: `group-024840-178a76c8a751`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/gstglquery.c`
- **Purpose:** Validates `GstGLQuery` lifecycle and misuse handling (`init/new/start/end/counter/result/free`) for `GST_GL_QUERY_TIME_ELAPSED` and `GST_GL_QUERY_TIMESTAMP`.
- **Key symbols/config:** Global `display/context`; fixture `setup/teardown`; GL-thread execution via `gst_gl_context_thread_add`; `ASSERT_CRITICAL` used to assert expected API contract violations.
- **Dependencies:** `gst/check/gstcheck.h`, `gst/gl/gl.h`, active GL context creation.
- **Integration role:** Regression gate for GL query API behavior, including proxy logging paths (`gst_gl_query_start_log`, `gst_gl_query_counter_log`).
- **Risks:** GPU/driver-dependent execution; tests rely on warnings/criticals and can be sensitive to behavior changes in assertion policy.
- **Study notes:** Good map of allowed/forbidden call sequences; use it as reference before changing GL query state machine semantics.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/gstglshader.c`
- **Purpose:** Tests `GstGLShader` + `GstGLSLStage` flow: compile+attach, separate compile/attach, detach, link, default shader usage, attribute lookups.
- **Key symbols/config:** `_test_*_gl` callbacks, `gst_gl_shader_new_default`, `gst_gl_shader_get_attribute_location("a_position"/"a_texcoord")`.
- **Dependencies:** GL context fixture, `gst/gl/gl.h`, shader/stage APIs.
- **Integration role:** Verifies basic shader pipeline contract used by GL-based elements.
- **Risks:** Minimal negative-path coverage; mostly happy-path checks, so subtle link/compile diagnostics are not deeply validated.
- **Study notes:** Confirms duplicate `gst_gl_shader_attach()` is accepted in this test scenario.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/gstglsl.c`
- **Purpose:** Exhaustive serialization/deserialization tests for GLSL version/profile helpers and `#version` parsing.
- **Key symbols/config:** Static truth tables (`glsl_versions`, `glsl_profiles`, valid/invalid version-profile combos, `glsl_str_map`).
- **Dependencies:** `gst/gl/gstglsl.h`, GLib string/memory helpers; no live GL context required.
- **Integration role:** Locks down canonical string forms and defaults imposed during parse/serialize round-trips.
- **Risks:** Table-driven exactness can break with intentional spec interpretation changes; may require synchronized updates across many arrays.
- **Study notes:** Distinguishes “valid for serialize” vs “valid after deserialize defaults” clearly; important when changing default profile rules.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/gstglslstage.c`
- **Purpose:** Validates creation/typing/compilation of default vertex and fragment GLSL stages.
- **Key symbols/config:** `gst_glsl_stage_new_default_vertex/fragment`, `gst_glsl_stage_get_shader_type`, compile checks.
- **Dependencies:** GL context + `gst/gl/gstglfuncs.h`.
- **Integration role:** Sanity gate for stage objects used by shader assembly tests and GL plugins.
- **Risks:** Small coverage surface; does not validate source text, compile logs, or failure paths.
- **Study notes:** Fragment stage creation is explicitly marshaled onto GL thread (`gst_gl_context_thread_add`).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/gstglupload.c`
- **Purpose:** End-to-end tests for `GstGLUpload`: raw data upload, GLMemory passthrough/reconfigure logic, and caps transform passthrough behavior.
- **Key symbols/config:** Global GL objects (`window/upload/shader/vbo/vao/fbo/fbo_tex`), test texture data (`WIDTH/HEIGHT=10`, `rgba_data`), DMABuf feature sets.
- **Dependencies:** `gst/gl/gl.h`, `gst/gl/gstglfuncs.h`, GL window/context threading, video caps/meta/sync meta.
- **Integration role:** Critical contract tests for negotiation (`GST_GL_UPLOAD_DONE/RECONFIGURE`), texture-target selection, and renderability of produced textures.
- **Risks:** High environment sensitivity (windowing/GL driver availability), global mutable state across tests, and potential flakiness in GL thread timing.
- **Study notes:** `test_upload_gl_memory` is the key negotiation test; `test_passthrough` validates feature-preserving caps transforms.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/gstlibscpp.cc`
- **Purpose:** C++ compatibility smoke test for a wide set of gst-plugins-base public headers.
- **Key symbols/config:** Massive include list across app/audio/fft/pbutils/riff/rtp/rtsp/sdp/tag/video; `test_init_macros` checks `GST_RTCP_BUFFER_INIT`/`GST_RTP_BUFFER_INIT`.
- **Dependencies:** C++ compiler, all listed public headers.
- **Integration role:** Prevents C-only constructs from leaking into public headers; ABI-facing hygiene.
- **Risks:** Compile-only style test with minimal runtime behavior coverage.
- **Study notes:** If new public headers are added, this file is a candidate to extend for C++ compatibility coverage.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/libsabi.c`
- **Purpose:** ABI compatibility test for public struct sizes/layout expectations.
- **Key symbols/config:** Architecture-selected `struct_*.h` include, `HAVE_ABI_SIZES` toggles strict size checking, `gst_check_abi_list(list, HAVE_ABI_SIZES)`.
- **Dependencies:** Platform/CPU macros (`HAVE_CPU_*`), generated struct-size lists.
- **Integration role:** Stability gate against accidental ABI breaks in plugins-base libs.
- **Risks:** Arch coverage depends on maintained struct tables; unsupported/new architectures may run with reduced strictness.
- **Study notes:** GL ABI structs can be included conditionally via `TEST_GST_GL_ABI_CHECK`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/mikey.c`
- **Purpose:** Tests MIKEY message construction, CS/SRTP map manipulation, payload composition, serialization, and deserialization.
- **Key symbols/config:** `GstMIKEYMessage`, payload types (`T`, `KEMAC`, `KEY_DATA`), byte-level expected fixtures (`test_data`, `test_data2`, `edata`).
- **Dependencies:** `gst/sdp/gstmikey.h`, GLib `GBytes`.
- **Integration role:** Guards binary layout and API behavior for MIKEY support used in SDP/security signaling contexts.
- **Risks:** Tight coupling to exact byte encoding; legitimate format evolution can require broad test fixture updates.
- **Study notes:** Good reference for expected payload nesting (`KEMAC` containing `KEY_DATA`) and round-trip parse checks.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/navigation.c`
- **Purpose:** Verifies navigation events/messages/queries API correctness.
- **Key symbols/config:** Custom `TestElement` implementing `GstNavigationInterface::send_event_simple`; validates parsed payload fields for each event type.
- **Dependencies:** `gst/video/navigation.h`, GObject type/interface machinery.
- **Integration role:** Ensures helper constructors/senders and parsers remain consistent for UI navigation control flows.
- **Risks:** Direct floating-point equality checks for coordinates/deltas; acceptable here due literal values but can be brittle if changed.
- **Study notes:** Covers both convenience senders (`gst_navigation_send_*`) and explicit event constructors.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/pbutils.c`
- **Purpose:** Broad regression suite for `libgstpbutils`: missing-plugin messaging, installer callouts, codec descriptions, codec parsing/mapping utilities, and MIME codec conversions.
- **Key symbols/config:** Large static caps/profile test vectors; helper script callouts via `GST_INSTALL_PLUGINS_HELPER`; many codec utility APIs (AAC/H264/H265/H266/VP9/VPX/AV1).
- **Dependencies:** `gst/pbutils/pbutils.h`, `gst/base/gstbitwriter.h`, filesystem/process APIs (`chmod`, temp files, `g_setenv`), GLib main loop for async callback.
- **Integration role:** Central safety net for user-visible codec metadata and installer workflows used by higher-level apps and playback/encoding UX.
- **Risks:** Some tests are OS-specific (`G_OS_UNIX`), exact-string expectations are brittle, and helper-callout behavior depends on runtime environment.
- **Study notes:** Especially important when touching `gst_codec_utils_*` or missing-plugin message schema; this file encodes many API invariants.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/profile.c`
- **Purpose:** Tests encoding profile/target creation, naming validation, caps derivation, persistence (`.gep`), discovery/listing, and extension inference.
- **Key symbols/config:** `CHECK_PROFILE` macro, profile file template `PROFILE_STRING`, random target naming, cleanup tracking via `profile_file_names`.
- **Dependencies:** `gst/pbutils/encoding-profile.h`, `encoding-target.h`, filesystem write access to user data dir (`g_get_user_data_dir()/gstreamer-1.0/...`).
- **Integration role:** Validates profile authoring and loading ecosystem used by encoding UIs/presets.
- **Risks:** Filesystem side effects and permissions can gate test coverage (`check_for_writeability`); random naming mitigates collisions but cleanup discipline is crucial.
- **Study notes:** `test_loading_profile` + `test_saving_profile` together define expected on-disk schema and object equivalence behavior.

