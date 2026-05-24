# Research: sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/nms-ifcfg-rh-writer.h

Source group: `group-003981-2e9267e26861`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/nms-ifcfg-rh-utils.c`
- **Purpose**: Shared utility layer for the ifcfg-rh plugin: file-name/path handling, route-file format detection, alias handling, ethtool name/ID mapping, and “well-known key” classification.
- **Important symbols/configuration**:
  - `utils_should_ignore_file()`: filters relevant files (`ifcfg-`, `keys-`, `route-`, `route6-`) and excludes backup/temp suffixes (`.bak`, `~`, `.orig`, `.rej`, `.rpmnew`, augtmp, rpm temp `;XXXXXXXX`).
  - `utils_get_ifcfg_name()`, `utils_detect_ifcfg_path()`: normalize between primary ifcfg and auxiliary files; handle alias (`ifcfg-eth0:1`) behavior.
  - `utils_has_route_file_new_syntax*_...()`: detects `ADDRESS<n>=...` route syntax vs legacy `ip route add`-style lines.
  - `_nm_ethtool_ifcfg_names[]` and `_get_ethtoolid_*_by_name()`: bidirectional mapping between ifcfg/kernel/ethtool CLI names and `NMEthtoolID`.
  - `nms_ifcfg_well_known_keys[]` + `nms_ifcfg_rh_utils_is_well_known_key()`: canonical key registry with flags (`PLAIN`, `NUMBERED`, `PREFIX`, keep-dirty behavior).
- **Dependencies**: GLib, NM core utility macros, `nm-ethtool-base`, constants from `nms-ifcfg-rh-common.h`, and `shvar` file API.
- **Integration role**: Central contract used by reader/writer/shvar for key validation, file routing, and ethtool option translation.
- **Risks**:
  - Key table drift can silently break read/write compatibility.
  - Numbered-tag logic treats bare tag as valid (`idx=-1`), which is intentional but subtle for tags like `ROUTING_RULE_`.
  - Alias detection depends on filesystem existence checks and colon naming assumptions.
- **Study notes**:
  - Start with `utils_detect_ifcfg_path()` and `nms_ifcfg_rh_utils_is_well_known_key()` to understand plugin acceptance boundaries.
  - Etthtool duplicate mappings are deliberate to absorb kernel-name aliases.

### `sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/nms-ifcfg-rh-utils.h`
- **Purpose**: Public utility header defining key-type metadata, ifcfg path/file helpers, numbered-tag helpers, and ethtool mapping APIs.
- **Important symbols/configuration**:
  - `NMSIfcfgKeyTypeFlags` and `NMSIfcfgKeyTypeInfo` define classification semantics.
  - `extern const NMSIfcfgKeyTypeInfo nms_ifcfg_well_known_keys[265];` is a hard size contract.
  - `numbered_tag(...)` macro enforces static-buffer usage and builds keys like `IPADDR2`.
  - Logging helper macros `NM_IFCFG_CONNECTION_LOG_*` standardize connection identity logging.
- **Dependencies**: `nm-connection`, `nm-ethtool-base`, and `shvar` types.
- **Integration role**: Shared ABI between writer/reader/shvar and any module that needs strict key/name handling.
- **Risks**:
  - Array size constant must match implementation table exactly.
  - Macro-heavy API (`numbered_tag`) can be misused if caller assumptions about buffer lifetime/size are wrong.
- **Study notes**:
  - Treat this as the policy surface; `utils.c` is the policy implementation.

### `sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/nms-ifcfg-rh-writer.c`
- **Purpose**: Main serializer from `NMConnection` to ifcfg-rh on-disk artifacts (`ifcfg-*`, `keys-*`, `route-*`, `route6-*`, cert blobs, alias files).
- **Important symbols/configuration**:
  - Entry points: `nms_ifcfg_rh_writer_can_write_connection()`, `nms_ifcfg_rh_writer_write_connection()`.
  - Two-phase flow:
    - `do_write_construct()`: build in-memory shvar + route/cert/secret payloads, validate unsupported features/conflicts.
    - `do_write_to_disk()`: persist files, secrets (`0600`), cert blobs (`0600`), routes, aliases.
  - Per-setting writers: wireless/security, wired, VLAN, bond, team, bridge/bridge-port, DCB, ethtool, proxy, user, SR-IOV, TC, match, hostname, IPv4/IPv6, routing rules.
  - Unsupported-property guardrails call `set_error_unsupported(...)` with migration guidance to keyfile.
  - Route conflict logic blocks static routes/rules/table when `rule-`/`rule6-` policy-routing files already exist.
- **Dependencies**: Large NM setting stack, `shvar` API, ifcfg utils/common, file I/O helpers, NM manager lookup for controller iface resolution.
- **Integration role**: Core persistence engine for legacy ifcfg-rh backend; bridges modern NM model into constrained shell-variable files.
- **Risks**:
  - Intentional lossy conversions (`FIXME(ifcfg-full-cycle)` markers; unsupported setting subsets; serialization format limitations).
  - Race acknowledged between write and reread/compare.
  - Complex quoting/list encoding (spaces, escaped tokens, enum/string forms) can cause subtle behavioral drift.
  - Mixed route formats and policy-routing side files produce hard-fail combinations.
- **Study notes**:
  - Read top-down by pipeline: `*_can_write` → `do_write_construct` → `do_write_to_disk` → reread.
  - For bug hunts, focus first on per-setting writer + corresponding reader symmetry and `svWriteFileWithoutDirtyWellknown()` behavior.

### `sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/nms-ifcfg-rh-writer.h`
- **Purpose**: Public writer interface for capability checks and connection persistence.
- **Important symbols/configuration**:
  - `NMSIfcfgRHWriterAllowFilenameCb`: caller hook to reject candidate filenames.
  - `nms_ifcfg_rh_writer_write_connection(...)`: supports writing new file in directory or updating existing path; optional reread outputs.
- **Dependencies**: `nm-connection` and GLib types.
- **Integration role**: Boundary used by settings plugin manager to persist connections through ifcfg-rh.
- **Risks**:
  - Caller must manage callback policy and output pointers correctly.
- **Study notes**:
  - This header is intentionally narrow; implementation complexity is entirely in `writer.c`.

### `sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/shvar.c`
- **Purpose**: Shell-variable file parser/editor/writer used by ifcfg-rh (`KEY=value` semantics with comments, quoting, duplicate-key handling, and key-indexing).
- **Important symbols/configuration**:
  - Data model:
    - `shvarLine`: parsed line with key/value, dirty bit, and shadow-chain for duplicates.
    - `shvarFile`: line list + hash index + fd + modified bit.
  - Parsing/escaping:
    - `svEscape()`, `_escape_ansic()`, `svUnescape_full()` implement bash-like quoting with compatibility hacks for older escaping behavior.
    - Invalid/unparsable values are treated as empty on read; preserved as commented `#NM:` records on write when needed.
  - Mutation and cleanup:
    - `svSetValue*`, `svUnsetAll`, `svUnsetDirtyWellknown`.
    - Enforces well-known-key checks (`ASSERT_key_is_well_known`) via `nms_ifcfg_rh_utils_is_well_known_key()`.
  - Persistence:
    - `svWriteFile()` rewrites file when modified; keeps unknown/invalid lines as comments where applicable.
- **Dependencies**: GLib, NM string/buffer/utils, CList container, ifcfg utils key taxonomy.
- **Integration role**: Foundational IO abstraction used by reader/writer for deterministic, minimally destructive edits of legacy config files.
- **Risks**:
  - Shell quoting/parsing edge cases are inherently complex; compatibility behavior may differ from strict shell semantics.
  - Duplicate-key resolution keeps last occurrence; earlier ones become shadowed and may be removed on mutation.
  - UTF-8 validation and non-text handling can silently coerce values.
- **Study notes**:
  - Understand `svUnescape_full()` state machine and `svWriteFile()` invalid-value fallback to debug most file-corruption or round-trip issues.
  - Key-type filtering in `_svKeyMatchesType()` drives selective cleanup/queries (routes, TC, SR-IOV, routing rules).

### `sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/shvar.h`
- **Purpose**: Public API for `shvar` file lifecycle, key/value read-write helpers, typed conversions, selective key operations, and safe auto-close integration.
- **Important symbols/configuration**:
  - `SvKeyType` flags classify keyed subsets (`ROUTE_SVFORMAT`, `IP4_ADDRESS`, `TC`, `USER`, `SRIOV_VF`, routing-rule v4/v6).
  - `svWriteFileWithoutDirtyWellknown()` wrapper enforces cleanup of unvisited dirty well-known keys before write.
  - `nm_auto_shvar_file_close` provides cleanup-compatible lifetime management.
- **Dependencies**: Uses NM/GLib fundamental types (`gboolean`, `gint64`, `GError`, `GType`, `NMTernary`).
- **Integration role**: Stable contract consumed by ifcfg reader/writer and tests for manipulating shell-style config files.
- **Risks**:
  - API semantics differentiate empty-string vs unset across `svSetValue`/`svSetValueStr` and `svGetValue`/`svGetValueStr`; misuse can change persistence behavior.
- **Study notes**:
  - Keep a small matrix for read/write variants (copy vs borrowed, empty-string handling) when auditing call sites.

