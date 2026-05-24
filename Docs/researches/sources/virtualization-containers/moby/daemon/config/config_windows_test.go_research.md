# Research: sources/virtualization-containers/moby/daemon/config/config_windows_test.go

Source group: `group-032412-31023de9ef82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/config/builder.go`
- **Purpose:** Defines daemon-side BuildKit builder config schema (GC policy, entitlements, history), with custom JSON (un)marshal logic and backward compatibility handling.
- **Important symbols/configuration:** `BuilderGCRule`, `BuilderGCFilter`, `BuilderGCConfig`, `BuilderHistoryConfig`, `BuilderEntitlements`, `BuilderConfig`; deprecated `KeepStorage`/`DefaultKeepStorage` are mapped to `ReservedSpace`/`DefaultReservedSpace`; `BuilderGCConfig.IsEnabled()` defaults to enabled when unset.
- **Dependencies:** `encoding/json`, `sort`, `strings`, internal `filters.Args`, BuildKit `bkconfig.Duration`.
- **Integration role:** Nested under daemon `CommonConfig.Builder`; controls cache-GC behavior and builder capabilities exposed to runtime config parsing.
- **Risks:** Filter parser accepts malformed entries (`strings.Cut` without `=` yields empty value), which avoids panic but may silently produce unintended filter keys; deprecated-form compatibility path can preserve old/bad shapes.
- **Study notes:** JSON marshal sorts filter keys for deterministic output; unmarshal lowercases filter names and trims spaces, so matching is case-insensitive.

## FILE: `sources/virtualization-containers/moby/daemon/config/builder_test.go`
- **Purpose:** Verifies Builder GC parsing behavior, backward compatibility, defaults, and regression safety.
- **Important symbols/configuration:** Tests `MergeDaemonConfigurations`, `BuilderGCConfig.IsEnabled`, deprecated `keepStorage`, old buggy filter object form, malformed filter regression (`unused-for2200h`).
- **Dependencies:** `gotest.tools`, `go-cmp`, internal `filters`.
- **Integration role:** Guards config-file compatibility across daemon upgrades and protects against panic regressions in GC filter parsing.
- **Risks:** Tests focus on parse-time correctness; they do not validate semantic correctness of GC rules against BuildKit behavior.
- **Study notes:** Case-insensitive JSON key handling is implicitly exercised (`"poliCy"`).

## FILE: `sources/virtualization-containers/moby/daemon/config/config.go`
- **Purpose:** Core daemon config model and lifecycle: defaults, file decode, conflict detection (flags vs file), merge, sanitize, and validation.
- **Important symbols/configuration:** Constants (API min/max, defaults), `CommonConfig`, `NetworkConfig`, `DNSConfig`, `Proxies`, `New`, `MergeDaemonConfigurations`, `getConflictFreeConfiguration`, `findConfigurationConflicts`, `Validate`, `ValidateMinAPIVersion`, `MaskCredentials`, `Sanitize`, `migratedNamedConfig` (`host-gateway-ip` → `host-gateway-ips`).
- **Dependencies:** `mergo`, `pflag`, internal opts/versions/registry modules, Unicode BOM handling (`x/text/transform/unicode`), stdlib networking/url/json.
- **Integration role:** Central ingestion path for `daemon.json` + CLI flags before daemon startup/reload; platform files plug in via `setPlatformDefaults` and `validatePlatformConfig`.
- **Risks:** TODO-noted non-atomic reload validation order; flat key flattening can make deep-structure conflict handling subtle; some validations still treat zero-values permissively.
- **Study notes:** Strong practical compatibility: supports UTF-8 BOM and UTF-16 BOM config files; `ValuesSet` tracks explicit file-provided keys to preserve nullable booleans against default flag values.

## FILE: `sources/virtualization-containers/moby/daemon/config/config_linux.go`
- **Purpose:** Linux-specific config extensions, defaults, binary lookup logic, and Linux-only validation.
- **Important symbols/configuration:** Linux `Config` fields (`Runtimes`, `SeccompProfile`, `Rootless`, `CgroupNamespaceMode`, etc.), `setPlatformDefaults`, `lookupBinPath`, `validatePlatformConfig`, `validatePlatformExecOpt`, `verifyUserlandProxyConfig`, `validateFirewallBackend`, `validateFwMarkMask`.
- **Dependencies:** containerd cgroups/log, Docker rootless/homedir/libnetwork bridge validation, stdlib `exec`/`filepath`/`strconv`.
- **Integration role:** Supplies OS-specific defaults and checks invoked from shared `New()` / `Validate()`.
- **Risks:** If `docker-proxy` is missing, default lookup failure is only debug-logged at init; runtime validation later enforces path only when proxy enabled. Path resolution behavior depends on system layout and PATH/libexec conventions.
- **Study notes:** Rootless mode rewrites `Root`, `ExecRoot`, and `Pidfile`; cgroup namespace default switches by cgroups v1/v2 mode.

## FILE: `sources/virtualization-containers/moby/daemon/config/config_linux_test.go`
- **Purpose:** Linux-focused tests for merge/conflict semantics, host-gateway migration rules, feature flags, legacy-key tolerance, and firewall mark parsing.
- **Important symbols/configuration:** `TestGetConflictFreeConfiguration`, `TestDaemonConfigurationHostGatewayIP`, `TestDaemonLegacyOptions`, `TestValidateAcceptFwMarkMark`.
- **Dependencies:** `pflag`, daemon/internal opts wrappers, `gotest.tools`, `cmpopts` for `netip.Addr`.
- **Integration role:** Regression net around Linux-specific config edge cases and migration behavior.
- **Risks:** Mostly parser/validation-level checks; does not exercise downstream runtime effects of accepted values.
- **Study notes:** Host-gateway tests are comprehensive for old/new key coexistence and flag/file conflict joining.

## FILE: `sources/virtualization-containers/moby/daemon/config/config_test.go`
- **Purpose:** Cross-platform core tests for config loading, encoding handling, conflict detection, validation errors, reload behavior, and credential masking.
- **Important symbols/configuration:** Unicode BOM/UTF-16 decode tests, unknown key detection, default-address-pools regression (#40711), `ValidateMinAPIVersion`, `Reload` behavior with missing/bad config, `MaskCredentials`, `Sanitize`.
- **Dependencies:** `mergo`, `pflag`, `gotest.tools`, `go-cmp`, `x/text/encoding`.
- **Integration role:** Protects high-level config pipeline correctness and compatibility for common daemon startup/reload paths.
- **Risks:** Some reload tests rely on environment conditions (root checks) and may not fully represent all deployment paths.
- **Study notes:** Includes explicit transformer helper to force overwrite specific `CommonConfig` fields during merge tests.

## FILE: `sources/virtualization-containers/moby/daemon/config/config_windows.go`
- **Purpose:** Windows-specific config defaults and validation shim over common config.
- **Important symbols/configuration:** Windows `StockRuntimeName` empty (auto-detect behavior), `WindowsV1RuntimeName`, Windows `setPlatformDefaults` (ProgramData paths), `validatePlatformConfig` (rejects `firewall-backend`), `validatePlatformExecOpt` (allows `isolation`, rejects `native.cgroupdriver`).
- **Dependencies:** containerd log, stdlib path/env/errors.
- **Integration role:** OS-specific plug-in for shared config lifecycle; keeps Windows behavior intentionally minimal compared to Linux.
- **Risks:** MTU option accepted-but-ignored (warn only), which can surprise operators expecting enforcement.
- **Study notes:** Windows config struct currently has no platform-only daemon fields beyond inherited common config.

## FILE: `sources/virtualization-containers/moby/daemon/config/config_windows_test.go`
- **Purpose:** Basic Windows merge test ensuring config-file + flag merge semantics and log settings application.
- **Important symbols/configuration:** `TestDaemonConfigurationMerge` validates debug/autorestart/log-driver/log-opt final values.
- **Dependencies:** `pflag`, `gotest.tools`, daemon `opts`.
- **Integration role:** Minimal sanity check that shared merge pipeline works with Windows platform config type.
- **Risks:** Coverage is narrow; does not test Windows-specific validation branches (`firewall-backend`, MTU warning, exec-opt constraints).
- **Study notes:** Mirrors Linux merge patterns but omits Linux-only fields.

## FILE: `sources/virtualization-containers/moby/daemon/config/opts.go`
- **Purpose:** Parses daemon `node-generic-resources` strings into API objects.
- **Important symbols/configuration:** `ParseGenericResources` delegates to `swarmkit/genericresource.Parse`, then converts via `cluster/convert.GenericResourcesFromGRPC`.
- **Dependencies:** Swarm API types, swarmkit genericresource parser, daemon cluster conversion package.
- **Integration role:** Called from `Validate()` to enforce format correctness of node generic resources.
- **Risks:** Semantic limits come from external parser/converter behavior; this wrapper adds little normalization.
- **Study notes:** Returns `nil,nil` on empty input, which simplifies callers but means “unset” and “empty list” collapse at this layer.

