# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/neon/gstneonhttpsrc.h

Source group: `group-024291-7e87bd563f61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/neon/gstneonhttpsrc.c`

- **Purpose:** Implements `neonhttpsrc`, a GStreamer `GstPushSrc` HTTP/HTTPS source using libneon, including URI handling, request lifecycle, streaming reads, optional redirects, TLS verification behavior, and ICY/Shoutcast metadata handling.
- **Important symbols/configuration:** `MAX_READ_SIZE` (defined but not used here), `MAX_HTTP_REDIRECTS_NUMBER=5`, default properties (`location`, `proxy`, `user-agent`, `automatic-redirect`, `accept-self-signed`, `connect-timeout`, `read-timeout`, `iradio-mode`), `STATUS_IS_REDIRECTION(status)`, and error sentinels `HTTP_SOCKET_ERROR`/`HTTP_REQUEST_WRONG_PROXY`.
- **Core flow:** `start` initializes neon socket stack and opens first request; `fill` reads bytes via `gst_neonhttp_src_request_dispatch`; `stop` closes request/session and neon globals; `do_seek` reissues ranged GET and swaps session/request on success.
- **HTTP/TLS behavior:** Sends `GET`, optional `Range`, optional ICY header (`icy-metadata: 1`), user agent, and cookies; supports automatic 3xx follow via `Location`; TLS verify callback can allow self-signed certs when `accept-self-signed=true`.
- **Metadata integration:** Parses response headers (`Content-Length`, `icy-metaint`, `icy-name`, `icy-genre`, `icy-url`), sets `application/x-icy` caps when metaint exists, and pushes tag events for station metadata.
- **Dependencies:** GStreamer base/src + tags/caps/query APIs, GLib/GObject, libneon (`ne_session`, `ne_request`, `ne_socket`, redirect + SSL APIs), and environment variable `http_proxy`.
- **Integration role:** Registered via `GST_ELEMENT_REGISTER_DEFINE` and `GST_PLUGIN_DEFINE`; participates as a network source element and implements `GstURIHandler` for `http`/`https`.
- **Risks/quirks to note:** `is_seekable()` always returns `TRUE` while internal `src->seekable` may be set `FALSE` after failed ranged response; cookie header key is `"Cookies"` (not the common `"Cookie"`); proxy parser is strict and may reject common proxy URI forms; `set_location` fallback assigns `uri.host` to `DEFAULT_LOCATION` literal (full URL string), which looks suspicious for host-only field handling.
- **Study notes:** Good file to trace GStreamer source-element patterns (properties, start/stop/fill, query/seek) and libneon request lifecycle; review redirect + range semantics and proxy parsing closely if debugging interoperability.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/neon/gstneonhttpsrc.h`

- **Purpose:** Declares `GstNeonhttpSrc` type, class, and state fields backing the neon HTTP source element.
- **Important symbols/configuration:** GObject type/check macros (`GST_TYPE_NEONHTTP_SRC`, casts/checks), `GST_ELEMENT_REGISTER_DECLARE(neonhttpsrc)`, and public `gst_neonhttp_src_get_type()`.
- **State model:** Holds neon transport objects (`ne_session`, `ne_request`, parsed `ne_uri` for target/proxy), request settings (`user_agent`, `cookies`, `automatic_redirect`, `accept_self_signed`, timeouts), stream state (`content_size`, `eos`, `read_position`, `seekable`), and ICY mode toggle.
- **Dependencies:** GStreamer core/base (`gst.h`, `gstpushsrc.h`) and libneon headers (`ne_session.h`, `ne_request.h`, `ne_socket.h`).
- **Integration role:** Defines ABI/data contract used by `gstneonhttpsrc.c`; establishes this element as a `GstPushSrc` subclass.
- **Risks/notes:** Struct carries many mutable networking fields without explicit locking in this header/API; thread-safety assumptions are handled (or not) in implementation.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/neon/meson.build`

- **Purpose:** Build definition for the neon-based plugin in `gst-plugins-bad`.
- **Important symbols/configuration:** `neon_dep = dependency('neon', version: '>= 0.27', required: get_option('neon'))`; source/header lists; `plugin_sources` doc mapping; plugin library target name `gstneonhttpsrc`.
- **Dependencies:** Requires `gstbase_dep` and `neon_dep`; uses shared build args/include dirs (`gst_plugins_bad_args`, `configinc`).
- **Integration role:** Conditionally builds and installs plugin shared library into `plugins_install_dir` only if neon dependency is found.
- **Risks/notes:** Feature availability is build-time optional; if neon is missing or option disabled, element is absent at runtime, which can cause pipeline differences across builds/environments.

