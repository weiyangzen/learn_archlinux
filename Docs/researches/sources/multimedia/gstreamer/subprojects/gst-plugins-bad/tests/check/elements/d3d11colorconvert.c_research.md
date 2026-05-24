# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/d3d11colorconvert.c

Source group: `group-024624-281ca63b1c7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [cudafilter.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/cudafilter.c)
- **Purpose:** Verifies CUDA filter chains preserve `GstVideoTimeCodeMeta` across upload/convert/scale/download paths.
- **Important symbols/config:** `test_buffer_meta_common()`, `test_buffer_meta`, `check_cuda_available()`, `GST_CHECK_MAIN_NOFORK(cudafilter)`.
- **Dependencies:** `gst-harness`, `gst-video`, CUDA elements (`cudaupload`, `cudadownload`, `cudaconvert`, `cudascale`).
- **Integration role:** Acts as a GPU-memory metadata-regression guard for CUDA pipelines in `gst-plugins-bad`.
- **Risks:** Hardware/driver/plugin availability gates test execution; only one metadata type and limited caps are checked.
- **Study notes:** Good reference for forcing memory features via `capsfilter` and validating meta survival after GPU/CPU transitions.

### [curlfilesink.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/curlfilesink.c)
- **Purpose:** Validates local-file behavior of `curlfilesink` including property handling, writes, file rotation via `file-name`, missing-path failure, and `create-dirs`.
- **Important symbols/config:** `setup_curlfilesink()`, `test_set_and_play_buffer()`, `test_verify_file_data()`, tests `test_one_file`, `test_two_files`, `test_create_dirs`, etc.
- **Dependencies:** GStreamer check harness with manual src pad push, GLib filesystem APIs, libcurl-backed sink element.
- **Integration role:** Confirms sink state/property semantics and data persistence behavior from pipeline push to filesystem.
- **Risks:** Uses `/tmp` and random names (possible environment flakiness); mostly positive-path assertions; doesn’t validate partial-write/error-detail semantics.
- **Study notes:** Useful pattern for element-level push-mode sink tests without full pipeline construction.

### [curlftpsink.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/curlftpsink.c)
- **Purpose:** Property round-trip test for `curlftpsink`.
- **Important symbols/config:** Single `test_properties`; checks `location`, `file-name`, `ftp-port`, `epsv-mode`, `create-dirs`, `create-tmp-file`, `temp-file-name`.
- **Dependencies:** GStreamer check framework and plugin property registration.
- **Integration role:** Guards GObject property plumbing for FTP sink configuration surface.
- **Risks:** No transfer/network-path verification; duplicated `res_create_dirs` assertion (no dedicated assertion for a different field there).
- **Study notes:** Minimal baseline test; extend with behavioral tests against a mock FTP endpoint for stronger coverage.

### [curlhttpsink.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/curlhttpsink.c)
- **Purpose:** Property conformance test for HTTP sink auth/proxy/content headers.
- **Important symbols/config:** `test_properties`; exercises `user/passwd`, proxy fields, `content-type`, `use-content-length`.
- **Dependencies:** GStreamer check; no actual HTTP server interaction.
- **Integration role:** Ensures property getters/setters remain stable for app-side configuration.
- **Risks:** Pure config test; no validation of request emission, auth usage, or proxy behavior at runtime.
- **Study notes:** Good checklist of expected exposed properties for `curlhttpsink`.

### [curlhttpsrc.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/curlhttpsrc.c)
- **Purpose:** End-to-end behavior tests for `curlhttpsrc` using an in-process GIO HTTP server (status codes, redirects, cookies, repeated requests, byte-range downloads).
- **Important symbols/config:** `GioHttpServer`, `HttpRequest`, `server_callback()`, `run_test()`, `test_multiple_http_requests`, `test_range_get`; globals `redirect`, `cookies`.
- **Dependencies:** GIO socket services, GLib main loop, GStreamer pipeline/bus/probes, `fakesink`.
- **Integration role:** High-value protocol/streaming regression suite for source behavior under realistic HTTP conditions.
- **Risks:** Global mutable test state (`redirect`, `cookies`) can couple tests; async/state-machine complexity may be timing-sensitive; `run_test()` sets `res = TRUE` near end, which can mask status-code mismatch logic.
- **Study notes:** Strong reference for testing URI source lifecycle transitions (`READY`/`PLAYING`) like adaptive streaming components do.

### [curlsftpsink.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/curlsftpsink.c)
- **Purpose:** Verifies property round-trip across inherited layers (`GstCurlBaseSink`, `GstCurlSshSink`, `GstCurlSftpSink`).
- **Important symbols/config:** `test_properties`; includes SSH auth type, key files, known_hosts, host key fingerprints, passphrase, and `create-dirs`; conditional SHA256 checks via `CURL_AT_LEAST_VERSION(7, 80, 0)`.
- **Dependencies:** GStreamer check + libcurl SSH option availability.
- **Integration role:** Ensures deep property surface remains wired correctly across class hierarchy.
- **Risks:** Contains likely defects in test code: `g_free(res_host_pubkey_256)` typo (identifier mismatch), and `strlen("/zzz/known_host")` mismatch vs expected string with `s`; these can hide issues or break builds.
- **Study notes:** Good map of SFTP/SSH-related properties exposed by the sink.

### [curlsmtpsink.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/curlsmtpsink.c)
- **Purpose:** Property validation for SMTP sink mail metadata and POP retrieval settings.
- **Important symbols/config:** `test_properties`; fields include sender/recipients/subject/body, attachments count, SSL toggle, and POP credentials.
- **Dependencies:** GStreamer check and property definitions from `curlsmtpsink`.
- **Integration role:** Basic ABI/API guard for mail-related sink configuration.
- **Risks:** Property-name inconsistency (`"pop_user"` used in `g_object_get` while sets use `"pop-user"`), which may cause warnings/null results depending on property definitions.
- **Study notes:** Coverage is configuration-only; no SMTP transaction or MIME/attachment behavior is tested.

### [d3d11colorconvert.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/d3d11colorconvert.c)
- **Purpose:** Tests `d3d11convert` correctness and broad format-conversion compatibility.
- **Important symbols/config:** `test_d3d11_convert_rgba_reorder`, `run_convert_pipelne()`, format arrays (`YUV_FORMATS`, `RGB_FORMATS`, `PACKED_YUV_FORMATS`, `GRAY_FORMATS`), env gates `ENABLE_D3D11_CONVERSION_TEST` and `ENABLE_D3D11_VISUAL_TEST`.
- **Dependencies:** D3D11 elements (`d3d11upload/convert/download/videosink`), `videotestsrc`, `fakesink`, GLib main loop.
- **Integration role:** Regression net for GPU color conversion matrix across many format pairs and scaling scenario.
- **Risks:** Very large combinatorial runtime when conversion suite enabled; environment/device capability sensitivity; typo in helper name (`run_convert_pipelne`) is harmless but indicates low polish.
- **Study notes:** Good template for splitting “always-run minimal correctness” vs “opt-in exhaustive hardware matrix” tests.

### [d3d11videosink.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/d3d11videosink.c)
- **Purpose:** Stress test for `d3d11videosink` window-handle lifecycle under rapid resize and restart on Win32.
- **Important symbols/config:** global `fixture`, custom window proc messages `WM_FIXTURE_RESTART` / `WM_FIXTURE_TRICKY_RESTART`, bus sync handler sets `GstVideoOverlay` handle.
- **Dependencies:** Windows API (`HWND`, message loop, `MoveWindow`, `Sleep`), GLib threads, GStreamer overlay signaling.
- **Integration role:** Reproduces app-like UI thread pressure and pipeline churn to catch race/deadlock/window ownership issues.
- **Risks:** Timing/random sleep introduces nondeterminism; thread interactions and async window release are inherently flaky surfaces.
- **Study notes:** Useful example for testing sink/window embedding with real message loop rather than headless mock behavior.

### [dash_demux.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/dash_demux.c)
- **Purpose:** Comprehensive functional suite for `dashdemux`: parsing, multi-period playback, property validation, seek semantics, query responses, download error handling, and ContentProtection event emission.
- **Important symbols/config:** custom test-case type `GstDashDemuxTestCase`; HTTP callbacks `gst_dashdemux_http_src_start/create`; helper `run_seek_position_test`; error injector `test_fragment_download_error_src_create`; many MPD fixtures inlined as XML.
- **Dependencies:** `adaptive_demux_common.h` test framework, `GstTestHTTPSrc` callback injection, GStreamer bus/event/query APIs.
- **Integration role:** Core regression harness for adaptive streaming behavior and demux contract with downstream (appsink data/events/queries).
- **Risks:** Many magic byte/time thresholds (`4687`, segment sizes) tightly coupled to fixture MPDs; macro-heavy assertions can obscure failure localization; large inlined XML strings are maintenance-heavy.
- **Study notes:** Central file to understand expected `dashdemux` behavior under seeks/retries/errors and DRM metadata propagation; best starting point for adaptive demux test architecture.

