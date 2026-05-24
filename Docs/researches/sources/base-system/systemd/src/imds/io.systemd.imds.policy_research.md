# Research: sources/base-system/systemd/src/imds/io.systemd.imds.policy

Source group: `group-008654-99e46e62d6f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/imds/imds-generator.c`
- **Purpose**: systemd generator that decides at boot whether IMDS support should be enabled, then wires required units/drop-ins into early boot targets.
- **Important symbols/config**:
  - `arg_enabled` (`systemd.imds=`: `yes/no/auto`), `arg_import` (`systemd.imds.import=`), `arg_network_mode` (`systemd.imds.network=`).
  - `smbios_query()` checks DMI hwdb for `IMDS_VENDOR` to auto-detect support.
  - `smbios_get_modalias()` appends `chassis_asset_tag` (`cat...`) for Azure detection compatibility.
- **Dependencies**: proc-cmdline parsing, `sd-hwdb`, virtual DMI sysfs, generator helpers (`generator_add_symlink`, `write_drop_in`), container detection.
- **Integration role**:
  - Enables `systemd-imds-early-network.service` (unless network mode `off`),
  - enables `systemd-imdsd.socket`,
  - adds ordering drop-in for `systemd-imdsd@.service` after DMI device,
  - optionally enables `systemd-imds-import.service`.
- **Risks**:
  - Wrong/missing hwdb DMI metadata disables IMDS auto-enable path.
  - Early-boot dependencies on DMI/proc-cmdline parsing behavior.
- **Study notes**: Key boot-time policy gate; read together with `imdsd.c` network/setup paths and hwdb rules.

## FILE: `sources/base-system/systemd/src/imds/imds-tool.c`
- **Purpose**: user-facing CLI (`systemd-imds`) for querying IMDS data, dumping userdata, and importing IMDS-derived local state/credentials.
- **Important symbols/config**:
  - Actions: `ACTION_SUMMARY`, `ACTION_GET`, `ACTION_USERDATA`, `ACTION_IMPORT`.
  - Calls varlink method `io.systemd.InstanceMetadata.Get` (+ `GetVendorInfo`).
  - Supports `--well-known`, key suffixing rules, `--refresh`, `--cache`.
- **Dependencies**: `sd-varlink`, JSON dispatch, credential utilities, DNS RR helpers, file-atomic write helpers, `pcrextend_imds_userdata_now()` measurement hook.
- **Integration role**:
  - Client for `/run/systemd/io.systemd.InstanceMetadata` (falls back to launching `systemd-imdsd` child).
  - `--import` writes:
    - credentials into `/run/credstore` or `/run/credstore.encrypted`,
    - public address RRs into `/run/systemd/resolve/static.d/imds-public.rr`,
    - applied userdata snapshot to `/run/systemd/imds/userdata`.
- **Risks**:
  - Userdata import is permissive-but-defensive: only JSON object or `#systemd-userdata` marker; malformed entries partially skip.
  - Existing local credential names are not overwritten (can lead to stale local values).
  - NUL-containing userdata is rejected for import.
- **Study notes**: Good reference for contract shape of varlink `Get()` replies (`data` base64), and expected userdata schema (`systemd.credentials[]` with exactly one of `text|data|encrypted`).

## FILE: `sources/base-system/systemd/src/imds/imds-util.c`
- **Purpose**: shared IMDS helper implementations (key validation + enum/string mappings).
- **Important symbols/config**:
  - `imds_key_is_valid()` requires leading `/`, ASCII-only, no control chars.
  - `imds_well_known_table` and `imds_network_mode_table` string conversions.
  - `DEFINE_STRING_TABLE_LOOKUP_WITH_BOOLEAN(imds_network_mode, ..., IMDS_NETWORK_LOCKED)` gives boolean-style parsing default to `locked`.
- **Dependencies**: `string-table`, `string-util`, UTF/ASCII helpers.
- **Integration role**: canonical parser/formatter used by generator/tool/daemon for key/network/well-known handling.
- **Risks**: validation is intentionally superficial; semantic validity of path content is mostly deferred to provider/service behavior.
- **Study notes**: central place to confirm accepted well-known key names and network mode strings.

## FILE: `sources/base-system/systemd/src/imds/imds-util.h`
- **Purpose**: shared IMDS types/API declarations.
- **Important symbols/config**:
  - `ImdsNetworkMode`: `off`, `locked`, `unlocked`.
  - `ImdsWellKnown`: base/hostname/region/zone/public IPs/ssh-key/userdata variants.
  - `imds_well_known_can_suffix()` only allows suffix for `IMDS_BASE` and `IMDS_USERDATA_BASE`.
- **Dependencies**: systemd macro/string-table infra.
- **Integration role**: ABI-like contract between `imdsd`, `imds-tool`, and generator.
- **Risks**: suffix rule is critical; misuse causes request validation failures.
- **Study notes**: use this header as authoritative list of well-known categories and suffix semantics.

## FILE: `sources/base-system/systemd/src/imds/imdsd.c`
- **Purpose**: core IMDS daemon (`systemd-imdsd`) implementing retrieval, caching, retries, endpoint discovery, and varlink service.
- **Important symbols/config**:
  - Limits/timeouts: `TOKEN_SIZE_MAX`, `DATA_SIZE_MAX`, `REFRESH_USEC_*`, `RETRY_*`, overall timeout constants.
  - Security/routing: default fwmark `0x7FFF0815`; optional locked-route setup.
  - `Context` encapsulates request state, cache/token state, child workers, event sources.
  - Endpoint discovery source priority encoded by `EndpointSource`: user > env > proc-cmdline > credentials > udev.
- **Dependencies**:
  - Networking/HTTP: libcurl wrapper (`curl-glue`), rtnetlink, socket options (`SO_MARK`, interface binding).
  - IPC: varlink server/client, polkit async auth for unprivileged `Get`.
  - Device/config sources: udev DMI properties, credentials, env, kernel cmdline.
  - Persistence: runtime cache files + xattrs (`user.imds.timestamp`, optional `user.imds.result`).
- **Integration role**:
  - Serves `io.systemd.InstanceMetadata.Get` and `GetVendorInfo`.
  - Direct mode: query known interface.
  - Indirect mode: spawn child `systemd-imdsd` per interface, race/aggregate via varlink.
  - Supports `--setup-network` to generate `/run/systemd/network/85-imds-early.network` and resolved static RR file for IMDS endpoint.
- **Risks**:
  - Cache depends on xattr support/behavior; failures can turn into retrieval errors.
  - Multi-interface child orchestration is complex (retry timing, transient vs terminal varlink error mapping).
  - Endpoint misconfiguration can silently disable service (`NotSupported`) unless explicitly inspected.
  - Sensitive token/data handling in runtime cache requires correct permissions and lifecycle expectations.
- **Study notes**:
  - Read flow: `run()` → source discovery → `vl_server()`/`cmdline_run()`.
  - For retrieval behavior, follow `vl_method_get()` → cache check → token/data acquisition callbacks (`curl_on_finished`).
  - For policy/security behavior, correlate with `io.systemd.imds.policy`.

## FILE: `sources/base-system/systemd/src/imds/io.systemd.imds.policy`
- **Purpose**: Polkit policy for IMDS data acquisition action.
- **Important symbols/config**:
  - Action id: `io.systemd.imds.get`.
  - Defaults: `allow_any`, `allow_inactive`, `allow_active` all `auth_admin_keep`.
- **Dependencies**: consumed by polkit and referenced by daemon polkit checks.
- **Integration role**: authorizes non-root/non-self varlink callers in `vl_method_get()`.
- **Risks**: policy is broad admin-auth based; deployments may need tighter local policy overrides.
- **Study notes**: aligns with daemon’s `varlink_verify_polkit_async(..., "io.systemd.imds.get", ...)`.

## FILE: `sources/base-system/systemd/src/imds/meson.build`
- **Purpose**: build/install wiring for IMDS components.
- **Important symbols/config**:
  - Guarded by `ENABLE_IMDS`.
  - Builds:
    - `systemd-imdsd` (from `imdsd.c`, extracts `imds-util.c`),
    - `systemd-imds` (from `imds-tool.c`, links objects from `systemd-imdsd` target),
    - `systemd-imds-generator` (from `imds-generator.c`, also reuses `systemd-imdsd` objects).
  - Installs `io.systemd.imds.policy` into polkit policy dir.
- **Dependencies**: systemd meson templates (`libexec_template`, `generator_template`), feature flag config.
- **Integration role**: ensures shared IMDS codepaths are reused across daemon/tool/generator and policy is deployed.
- **Risks**: object reuse across executables can hide coupling; changes in shared objects affect multiple binaries.
- **Study notes**: feature can be entirely absent when `ENABLE_IMDS` is off; account for this in downstream packaging/tests.

