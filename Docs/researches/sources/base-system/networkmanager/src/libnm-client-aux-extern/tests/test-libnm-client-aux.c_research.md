# Research: sources/base-system/networkmanager/src/libnm-client-aux-extern/tests/test-libnm-client-aux.c

Source group: `group-004000-a1ab8d0f1a31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/libnm-client-aux-extern/tests/meson.build`

**Purpose**
- Defines and registers the `test-libnm-client-aux` unit test binary for `libnm-client-aux-extern`.

**Important symbols/config**
- `executable('test-libnm-client-aux', 'test-libnm-client-aux.c', ...)`: builds the test program.
- `dependencies`: `libnm_dep`, `glib_dep` (public APIs and GLib test/runtime support).
- `link_with`: internal aux/static libs (`libnm_core_aux_extern`, `libnm_log_null`, `libnm_glib_aux`, `libnm_std_aux`, `libc_siphash`).
- `test(...)`: runs via `test_script` with `test_args` and passes built executable path.

**Dependencies and integration role**
- Integrates this test into Meson/CI test execution pipeline.
- Pulls both external-facing NM API deps and internal helper libs, indicating this test exercises parsing/helpers that live across aux layers.

**Risks**
- Tight linkage to multiple internal libs can make test build fragile if aux lib split/renames change.
- Runtime behavior depends on shared `test_script` and `test_args`; breakage there affects test discoverability/execution.

**Study notes**
- If test registration fails in CI, check `test_script` contract and whether `exe.full_path()` is expected by harness.
- This file is purely orchestration; test intent/details are entirely in `test-libnm-client-aux.c`.

---

## FILE: `sources/base-system/networkmanager/src/libnm-client-aux-extern/tests/test-libnm-client-aux.c`

**Purpose**
- Validates string parsing/serialization round-trips for:
  - `NMTeamLinkWatcher` representations.
  - `NMWireGuardPeer` representations.
- Confirms canonical formatting and field-level extraction semantics.

**Important symbols/config**
- `_team_link_watcher_from_string_impl(...)`: parses input, reserializes, reparses variants, asserts structural equality.
- `_team_link_watcher_from_string(...)` macro: variadic wrapper using `NM_NARG`/`NM_MAKE_STRV`.
- `_team_link_watcher_cmp(...)` macro: checks all watcher getters (name, delays, interval, missed-max, hosts, vlanid, flags).
- `test_team_link_watcher_tofro_string()`: coverage of defaulting, whitespace tolerance, boolean aliases, and ARP watcher flag combinations.
- `test_wireguard_peer()`: table-driven test matrix for valid/invalid peer strings.
- WireGuard parser/formatter APIs under test:
  - `_nm_utils_wireguard_peer_from_string`
  - `_nm_utils_wireguard_peer_to_string`
  - `nm_wireguard_peer_get_*` getters.
- Test registration:
  - `/libnm-core-aux/test_team_link_watcher_tofro_string`
  - `/libnm-core-aux/test-wireguard-peer`

**Dependencies**
- Headers from client/core/glib aux layers:
  - `nm-default-client.h`
  - `nm-libnm-core-aux.h`
  - `nm-libnm-core-utils.h`
  - `nm-test-utils.h`
- GLib test/assert framework (`g_assert*`, `g_test_add_func`, `g_test_run`).
- NM auto-cleanup macros (`nm_auto_unref_*`, `gs_free`, `gs_free_error`).

**Integration role**
- Serves as behavioral contract tests for parser stability and canonicalization logic used by NetworkManager config/string handling.
- Protects compatibility for user-provided key/value strings and normalized serialization output.

**Risks**
- Canonical-string assertions are strict; intentional formatter changes will cause broad test churn.
- Cases are hand-curated; untested edge cases (duplicate keys, extreme numeric bounds, unusual hostname/IPv6 forms) could still regress.
- Uses internal `_nm_utils_*` APIs; refactors of internal symbols can break tests even if public behavior is unchanged.

**Study notes**
- `team_link_watcher` tests emphasize semantic equivalence across reordered/whitespace-varied input.
- WireGuard tests validate:
  - Endpoint formats (IPv4, bracketed/unbracketed IPv6, DNS host).
  - Allowed-IPs parsing with `;` separator.
  - Keepalive numeric parsing.
  - Preshared key flags normalization (string flag to numeric canonical form).
  - Robust rejection of malformed keys, addresses, unknown attributes, and missing values.
- Good starting point for extending parser behavior: add rows to `tests[]` first, then adapt parser to preserve canonicalization expectations.

