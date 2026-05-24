# Research: sources/security/openssl/util/perl/OpenSSL/Test/Simple.pm

Source group: `group-027231-46eb4fda35c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/util/perl/OpenSSL/Test/Simple.pm`

**Purpose**
- Provides a minimal wrapper (`simple_test`) for common “run one test binary if required algos are enabled” cases in OpenSSL’s Perl test framework.
- Reduces boilerplate compared to manual `setup`, skip planning, and `run(test(...))`.

**Important symbols / configuration**
- Exported API: `simple_test`.
- `simple_test($name, $prgr, @algos)`:
- Calls `setup($name)` (test environment init).
- Uses `disabled(@algos)` from `OpenSSL::Test::Utils` to decide `plan skip_all`.
- Otherwise sets `plan tests => 1` and asserts `ok(run(test([$prgr])), "running $prgr")`.
- Skip message formatting differs for 1 algo vs multiple algos (uses `pop` to format “…and last”).

**Dependencies**
- `OpenSSL::Test` (`setup`, `plan`, `ok`, `run`, `test`).
- `OpenSSL::Test::Utils` (`disabled`).

**Integration role**
- Convenience entry point for many small algorithm-specific test scripts in OpenSSL.
- Sits above core harness primitives; does not replace complex test orchestration.

**Risks / edge cases**
- `@algos` is mutated (`pop`) during skip-message construction (local only, low risk).
- `disabled()` is compatibility alias to `anydisabled`; behavior is “skip if any required feature is disabled”.
- Assumes caller passes test program name resolvable by OpenSSL test harness conventions.

**Study notes**
- Good example of Perl test-harness ergonomics: centralize skip logic + single assertion pattern.
- Useful for identifying how OpenSSL expects simple binary tests to be structured.

---

## FILE: `sources/security/openssl/util/perl/OpenSSL/Test/Utils.pm`

**Purpose**
- Shared utility layer for OpenSSL Perl tests: feature-disable checks, protocol availability lookup, config access, and IPv4/IPv6 capability probing.

**Important symbols / configuration**
- Exported API: `alldisabled`, `anydisabled`, `disabled`, `config`, `available_protocols`, `have_IPv4`, `have_IPv6`.
- Global caches loaded from `configdata.pm`: `%available_protocols`, `%disabled`, `%config`, `%target`; guarded by `$configdata_loaded`.
- `load_configdata()` lazily `require`s build-generated `configdata.pm` via `bldtop_file(...)`.
- Disable logic:
- `check_disabled(@features)` maps feature names (case-insensitive via `lc`) to 1/0.
- `anydisabled` / `alldisabled` return array in list context, boolean aggregate in scalar context.
- `disabled` kept as backward-compatible alias to `anydisabled`.
- Protocol lookup:
- `available_protocols("tls"|"dtls")` returns configured protocol tokens from `%available_protocols`.
- IP capability checks:
- `check_IP($addr)` attempts listeners with `IO::Socket::IP`, then `INET6`, then `INET`.
- `have_IPv4` caches result of `check_IP("127.0.0.1")`.
- `have_IPv6` first enforces build/target disables (`OPENSSL_USE_IPV6=0` in `CPPDEFINES`/`target{defines}`), else probes `::1`.

**Dependencies**
- `OpenSSL::Test` default exports plus `bldtop_file`.
- Build artifact: `configdata.pm`.
- Optional runtime Perl modules: `IO::Socket::IP`, `IO::Socket::INET6`, `IO::Socket::INET`.

**Integration role**
- Central policy point for “is this feature/test runnable on this build + host?” decisions across OpenSSL tests.
- Bridges compile-time config (`configdata.pm`) and runtime environment checks (socket binding).

**Risks / edge cases**
- `load_configdata()` uses `eval` and still sets `$configdata_loaded = 1` even if load/parsing fails; can silently degrade to empty config maps.
- `have_IPv6` assumes `CPPDEFINES` / `target{defines}` are array refs; malformed configdata could cause runtime issues.
- Socket probe uses bind/listen capability on loopback as proxy for protocol support; container/network policy can affect outcomes.

**Study notes**
- Important Perl-context behavior: same function returns vectors or booleans depending on caller context.
- Shows OpenSSL test philosophy: skip based on both build flags and host capability, with cached checks to reduce overhead.


