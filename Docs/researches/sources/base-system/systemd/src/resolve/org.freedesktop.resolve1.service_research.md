# Research: sources/base-system/systemd/src/resolve/org.freedesktop.resolve1.service

Source group: `group-008788-36cb055b0632`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/resolve/RFCs`
- **Purpose:** Maintainer-facing implementation matrix mapping DNS-related RFCs to `resolved` support status.
- **Important symbols/config:** Status legend (`Y`, `D`, `!`, `~`, `?`, blank=in progress) and per-RFC annotations; includes an additional IAB statement on dotless domains.
- **Dependencies:** No code dependency; process/documentation dependency for feature tracking and standards alignment.
- **Integration role:** Serves as a roadmap/checklist for protocol coverage and prioritization in `systemd-resolved`.
- **Risks:** Manual and potentially stale; uses old `tools.ietf.org` URLs; status meanings are concise and can be interpreted inconsistently.
- **Study notes:** Cross-check `!`, `?`, and blank entries against current resolver behavior/tests to identify gaps vs intentional non-support.

## `sources/base-system/systemd/src/resolve/fuzz-dns-packet.c`
- **Purpose:** LibFuzzer harness for DNS packet parser/extractor robustness.
- **Important symbols/config:** `LLVMFuzzerTestOneInput`, `outside_size_range`, `DNS_PACKET_SIZE_MAX`, `DNS_PACKET_HEADER_SIZE`, `dns_packet_extract`.
- **Dependencies:** `dns-packet.h`, `fuzz.h`, allocator/cleanup helpers, packet blob append/extract APIs.
- **Integration role:** Exercised through fuzz target in build; validates parser behavior on malformed/truncated/random packets.
- **Risks:** `assert_se` turns violated assumptions into hard failures (good for fuzz signal, but strict); parse helper errors in setup are fatal by design.
- **Study notes:** Header-padding path for short inputs is key: ensures extractor always sees at least minimum header bytes.

## `sources/base-system/systemd/src/resolve/fuzz-dns-packet.options`
- **Purpose:** LibFuzzer runtime options for the DNS packet harness.
- **Important symbols/config:** `max_len = 65536`.
- **Dependencies:** Consumed by libFuzzer target runner.
- **Integration role:** Caps generated input size, matching packet-size ceiling expectations.
- **Risks:** If parser limits change and this doesn’t, fuzz coverage/perf may drift.
- **Study notes:** Keep aligned with `DNS_PACKET_SIZE_MAX` assumptions.

## `sources/base-system/systemd/src/resolve/fuzz-etc-hosts.c`
- **Purpose:** Fuzzing harness for `/etc/hosts` parser.
- **Important symbols/config:** `data_to_file`, `etc_hosts_parse`, `EtcHosts` lifecycle via `etc_hosts_clear`.
- **Dependencies:** `resolved-etc-hosts.h`, fuzz/file helpers.
- **Integration role:** Stress-tests hosts parsing logic against arbitrary file contents.
- **Risks:** Parser return is intentionally ignored, so only crashes/assertions are signal.
- **Study notes:** Good companion to unit tests for malformed line/token edge cases.

## `sources/base-system/systemd/src/resolve/fuzz-resource-record.c`
- **Purpose:** Fuzzing harness for DNS RR parse/copy/format/serialize paths.
- **Important symbols/config:** `dns_resource_record_new_from_raw`, `dns_resource_record_copy/equal`, `to_string`, `to_json`, `to_wire_format` (both canonical modes).
- **Dependencies:** `dns-rr`, `dns-packet`, `sd-json`, memstream utilities.
- **Integration role:** Exercises multiple RR code paths from one input, broadening parser/serializer coverage.
- **Risks:** Heavy per-input work can reduce exec/s; assertions enforce invariants and may expose regressions quickly.
- **Study notes:** This harness is useful for catching round-trip inconsistencies between raw/JSON/wire representations.

## `sources/base-system/systemd/src/resolve/meson.build`
- **Purpose:** Build/install/test/fuzz definition for `systemd-resolved` and `resolvectl`.
- **Important symbols/config:** `ENABLE_RESOLVE` gate, source/extract lists, gperf `custom_target`s, `ENABLE_DNS_OVER_TLS` conditional source, templates for tests/fuzz.
- **Dependencies:** `libidn2`, `openssl` flags, gperf, jinja2, systemd build templates/objects.
- **Integration role:** Wires daemon, CLI, tests, fuzzers, D-Bus policy/service files, compat symlinks, and sample config installation.
- **Risks:** Large source list is maintenance-sensitive; conditional feature mismatches can cause build/runtime skew.
- **Study notes:** The `objects : ['systemd-resolved']` reuse pattern is central for tests/fuzz binaries.

## `sources/base-system/systemd/src/resolve/org.freedesktop.resolve1.conf`
- **Purpose:** D-Bus bus policy for `org.freedesktop.resolve1`.
- **Important symbols/config:** `policy user="systemd-resolve"` ownership/send/receive; default context allows send/receive to/from service.
- **Dependencies:** D-Bus daemon policy loader.
- **Integration role:** Enables service ownership and baseline message routing; method-level authorization is handled elsewhere (polkit/service logic).
- **Risks:** Broad default send access means privilege boundaries rely on daemon-side checks and polkit.
- **Study notes:** Read alongside `.policy` file to understand effective access control.

## `sources/base-system/systemd/src/resolve/org.freedesktop.resolve1.policy`
- **Purpose:** Polkit authorization definitions for privileged `resolve1` operations.
- **Important symbols/config:** Action IDs for set/revert/monitor/cache/statistics/service registration; defaults mostly `auth_admin` / `auth_admin_keep`; owner annotation `unix-user:systemd-resolve`.
- **Dependencies:** polkitd and daemon’s polkit integration.
- **Integration role:** Governs who can perform mutable/sensitive resolver operations through D-Bus/varlink paths.
- **Risks:** Many near-duplicate action blocks increase drift risk when adding/removing operations.
- **Study notes:** Map each action ID to CLI verbs/method calls in `resolvectl.c` for security review completeness.

## `sources/base-system/systemd/src/resolve/org.freedesktop.resolve1.service`
- **Purpose:** D-Bus service activation mapping for `org.freedesktop.resolve1`.
- **Important symbols/config:** `Name=org.freedesktop.resolve1`, `Exec=/bin/false`, `SystemdService=dbus-org.freedesktop.resolve1.service`.
- **Dependencies:** D-Bus + systemd service activation bridge.
- **Integration role:** Delegates activation to systemd unit rather than direct process launch from D-Bus.
- **Risks:** If systemd unit aliasing is broken, bus name activation fails.
- **Study notes:** `Exec=/bin/false` is intentional in systemd-activated D-Bus service files.

## `sources/base-system/systemd/src/resolve/resolv.conf`
- **Purpose:** Static stub resolver config template for local clients using `systemd-resolved`.
- **Important symbols/config:** `nameserver 127.0.0.53`, `options edns0 trust-ad`, `search .`.
- **Dependencies:** Client resolver libraries honoring `/etc/resolv.conf` symlink model.
- **Integration role:** Installed file used when `/etc/resolv.conf` points to systemd’s stub config.
- **Risks:** Third-party software reading this file directly (instead of `/etc/resolv.conf`) can break alternate setups.
- **Study notes:** Comments define supported operational modes and intended symlink management.

## `sources/base-system/systemd/src/resolve/resolvconf-compat.c`
- **Purpose:** Compatibility argument/parser layer for `resolvconf`-style invocations.
- **Important symbols/config:** `LookupType` enum; `parse_stdin()` for `nameserver/domain/search`; `resolvconf_parse_argv()` option handling and env overrides (`IF_EXCLUSIVE`, `IF_PRIVATE`).
- **Dependencies:** shared globals from `resolvectl` (`arg_set_dns`, `arg_set_domain`, `arg_mode`, etc.), option parser, interface-mangling helper.
- **Integration role:** Translates legacy CLI/input conventions into internal `resolvectl` execution modes and argument vectors.
- **Risks:** `parse_nameserver/parse_search_domain` errors are ignored in `parse_stdin` call sites, so malformed/OOM parse failures could be silently dropped.
- **Study notes:** `-x` behavior maps to adding `~.` route-only domain; no-domain input explicitly clears existing domains via empty-string marker.

## `sources/base-system/systemd/src/resolve/resolvconf-compat.h`
- **Purpose:** Header exposing compat parser entrypoint.
- **Important symbols/config:** `int resolvconf_parse_argv(int argc, char *argv[]);`
- **Dependencies:** Included by `resolvectl.c`.
- **Integration role:** Keeps `resolvconf` parser decoupled as a separate translation unit.
- **Risks:** Minimal; single-function interface.
- **Study notes:** Behavior/state transfer happens through shared globals declared in `resolvectl.h`.

## `sources/base-system/systemd/src/resolve/resolvectl.c`
- **Purpose:** Main CLI implementation for `resolvectl`, plus compatibility behavior for `systemd-resolve` and `resolvconf`.
- **Important symbols/config:** Global CLI state (`arg_*`), `ExecutionMode`, `RawType`, `StatusMode`; verb handlers via `VERB(...)`; main entry in `run()`.
- **Dependencies:** Heavy use of `sd-bus`, `sd-varlink`, `sd-json`, `sd-event`, netlink helpers, DNS RR/packet helpers, polkit agent, OpenSSL-gated OpenPGP support.
- **Integration role:** Primary control/query client for `systemd-resolved`; talks to D-Bus manager interfaces and varlink monitor/config endpoints; provides output formatting (table/text/JSON/raw).
- **Risks:** Large monolithic file with many mutable globals increases coupling and regression surface; compat/native parsing differences are subtle; behavior depends on daemon API availability (some fallback logic exists, e.g., `SetLinkDNSEx`→`SetLinkDNS`).
- **Study notes:** Key flows to trace:
  - Parse args (`native_parse_argv`/`compat_parse_argv`/`resolvconf_parse_argv`).
  - Dispatch verbs (`dispatch_verb`, `compat_main` translation).
  - Method calls (`Resolve*`, `SetLink*`, `Revert*`, monitor/statistics/cache/server-state varlink calls).
  - Flag semantics are often negative (`SD_RESOLVED_NO_*`) toggled by boolean options.

## `sources/base-system/systemd/src/resolve/resolvectl.h`
- **Purpose:** Shared interface/globals for `resolvectl` and compatibility modules.
- **Important symbols/config:** `ExecutionMode` enum; extern globals (`arg_mode`, `arg_set_dns`, `arg_set_domain`, `arg_disable_default_route`, `arg_ifindex_permissive`); interface mangling APIs.
- **Dependencies:** `shared-forward.h`; implemented in `resolvectl.c`.
- **Integration role:** Central contract for cross-file state used by compat parsers and main command logic.
- **Risks:** Exposed mutable globals create implicit dependencies between modules.
- **Study notes:** `ifname_resolvconf_mangle()` wrapper is the compat-specific interface parsing behavior (drops protocol suffix patterns).

