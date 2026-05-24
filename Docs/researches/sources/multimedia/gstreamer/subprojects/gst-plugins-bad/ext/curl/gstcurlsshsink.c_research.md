# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlsshsink.c

Source group: `group-024258-fe8527e3f99a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstcurlsshsink.c`
- **Purpose:** Implements `curlsshsink`, a `GstCurlBaseSink` subclass that configures libcurl for SSH/SFTP uploads and host-key handling.
- **Important symbols/configuration:**
  - Type/registration: `G_DEFINE_TYPE (GstCurlSshSink, ..., GST_TYPE_CURL_BASE_SINK)`.
  - Auth enum registration: `gst_curl_ssh_sink_auth_get_type()` exposes `none`, `pubkey`, `password`.
  - GObject properties: `ssh-auth-type`, `ssh-pub-keyfile`, `ssh-priv-keyfile`, `ssh-key-passphrase`, `ssh-knownhosts`, `ssh-host-pubkey-md5`, conditional `ssh-host-pubkey-sha256` (`CURL_AT_LEAST_VERSION(7,80,0)`), `ssh-accept-unknownhost`.
  - Core vmethod: `gst_curl_ssh_sink_set_options_unlocked()` sets `CURLOPT_SSH_*`, `CURLOPT_KEYPASSWD`, and installs `CURLOPT_SSH_KEYFUNCTION` / `CURLOPT_SSH_KEYDATA`.
  - Host-key callback: `curl_ssh_sink_sshkey_cb()` maps libcurl match results to `CURLKHSTAT_*`.
- **Dependencies:** GLib/GObject/GStreamer base classes, libcurl SSH APIs, and inherited behavior from `gstcurlbasesink`.
- **Integration role:** SSH-specific policy layer on top of shared curl sink transport; plugs into the base sink via class vmethod override.
- **Risks/edge cases:**
  - Default `ssh_auth_type = GST_CURLSSH_AUTH_NONE`, but `set_options_unlocked()` rejects unsupported types; element can fail unless user sets auth type explicitly.
  - `CURLOPT_SSH_KEYFUNCTION` is only invoked when `CURLOPT_SSH_KNOWNHOSTS` is set; `ssh-accept-unknownhost` has no effect otherwise.
  - MD5 host key validation checks only length (`32`), not hexadecimal charset.
  - Logs include sensitive-ish operational details (keyfile paths, passphrase presence warning).
- **Study notes:** Trace failure propagation through `bcsink->error`; compare with sibling sinks to confirm expected default-property behavior and whether auth default is intentional.

## `gstcurlsshsink.h`
- **Purpose:** Public/compile-time definition for `GstCurlSshSink` type, auth enum, and instance/class structs.
- **Important symbols/configuration:**
  - GObject type macros: `GST_TYPE_CURL_SSH_SINK`, cast/check helpers.
  - `GstCurlSshAuthType` mirrors libcurl constants (`CURLSSH_AUTH_*`).
  - Instance fields map directly to curl SSH options (`ssh_pub_keyfile`, `ssh_priv_keyfile`, `ssh_key_passphrase`, `ssh_knownhosts`, host-key fingerprints, unknown-host policy).
- **Dependencies:** `gstcurlbasesink.h`, libcurl headers, GStreamer core/base sink headers.
- **Integration role:** ABI/interface contract used by implementation and plugin registration.
- **Risks/edge cases:**
  - Tight coupling to libcurl enum values requires synchronization with libcurl headers.
  - Comments mention `CURLOPT_SSH_KNOWN_HOSTS` (underscore form) while code uses `CURLOPT_SSH_KNOWNHOSTS`; likely comment drift.
- **Study notes:** Confirm all struct fields are fully managed in `.c` finalize/set_property paths (they are freed/reset there).

## `gstcurltlssink.c`
- **Purpose:** Implements `curltlssink`, a TLS-capable sink configuration layer over `GstCurlBaseSink`.
- **Important symbols/configuration:**
  - Type/registration: `G_DEFINE_TYPE (GstCurlTlsSink, ..., GST_TYPE_CURL_BASE_SINK)`.
  - Properties: `ca-cert`, `ca-path`, `crypto-engine`, `insecure` (default `TRUE`).
  - Core vmethod: `gst_curl_tls_sink_set_options_unlocked()` sets `CURLOPT_USE_SSL`, SSL engine, CA cert/path, and verification flags (`CURLOPT_SSL_VERIFYPEER`, `CURLOPT_SSL_VERIFYHOST`).
- **Dependencies:** libcurl SSL/TLS options, GLib/GObject/GStreamer, shared base sink.
- **Integration role:** Central TLS policy for curl-based protocol sinks; reusable property-driven config entry point.
- **Risks/edge cases:**
  - **Potential locking bug:** `gst_curl_tls_sink_set_property()` calls `GST_OBJECT_UNLOCK (sink)` in the `PLAYING/PAUSED` branch without taking the lock first.
  - Security posture default is permissive (`insecure = TRUE`), so TLS verification is off unless changed or CA config set.
  - URL prefix check `!g_str_has_prefix(url, "http")` controls `CURLOPT_USE_SSL`; behavior depends on upstream URL scheme assumptions.
- **Study notes:** Prioritize validating lock/unlock correctness and whether default insecure mode is deliberate for backward compatibility.

## `gstcurltlssink.h`
- **Purpose:** Declares `GstCurlTlsSink` type and TLS-specific instance/class fields.
- **Important symbols/configuration:**
  - GObject macros for type casting/checking.
  - Instance fields: `ca_cert`, `ca_path`, `crypto_engine`, `insecure`.
  - Class vmethod signature aligns with base sink hook: `set_options_unlocked`.
- **Dependencies:** `gstcurlbasesink.h`, GStreamer headers, libcurl headers.
- **Integration role:** Header contract for TLS sink implementation and any code instantiating/configuring it.
- **Risks/edge cases:** Minimal in header itself; runtime behavior depends on `.c` property/state handling.
- **Study notes:** Use alongside `.c` to map property names to internal fields and curl options.

## `meson.build` (ext/curl)
- **Purpose:** Build manifest for the curl plugin (`gstcurl`), source/header doc aggregation, and dependency gating.
- **Important symbols/configuration:**
  - `curl_sources` includes both `gstcurlsshsink.c` and `gstcurltlssink.c`.
  - Requires `libcurl >= 7.55.0` via `dependency('libcurl', ...)`.
  - Probes `libssh2 >= 1.4.3` and emits `HAVE_SSH2` in configuration data.
  - Builds shared plugin library `gstcurl` with `gstbase_dep`, `curl_dep`, `winsock2`, `network_deps`.
- **Dependencies:** Meson build system, GStreamer base dependency, libcurl, optional libssh2 probe.
- **Integration role:** Entry point that decides whether curl plugin is built and installed; includes all curl sink/source components in one plugin target.
- **Risks/edge cases:**
  - SSH source files are always listed; this file itself does not per-file gate them on `ssh_dep`, so conditional compilation must be handled elsewhere.
  - Feature availability may vary by libcurl/libssh2 runtime capabilities despite successful build.
- **Study notes:** Follow `cdata.set('HAVE_SSH2', ...)` usage in other files to confirm exact SSH feature gating path.

