# Research: sources/base-system/glibc/nss/tst-reload2.root/subdir/etc/nsswitch.conf

Source group: `group-002511-c6262d6925c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/nss/tst-reload2.root/subdir/etc/group`

- **Purpose**: Minimal `group` database fixture for NSS test data.
- **Important symbols/configuration**: Single group entry `test3:x:123:` (`name:passwd:GID:members`), with empty member list.
- **Dependencies**: Used when NSS resolves groups via `files` backend (`/etc/group` parsing behavior).
- **Integration role**: Works with `nsswitch.conf` (`group: files`) to ensure group lookups in this test root come from this file, not custom test modules.
- **Risks**: Very sparse data; tests relying on supplementary members or multiple groups will not be covered.
- **Study notes**: GID `123` is likely chosen as deterministic fixture data; empty members tests base parsing path only.

## `sources/base-system/glibc/nss/tst-reload2.root/subdir/etc/hosts`

- **Purpose**: Hostname resolution fixture for NSS host lookups.
- **Important symbols/configuration**: One static mapping `1.2.3.4 test2`.
- **Dependencies**: Relevant only if `hosts` resolution path includes `files`; here it is controlled by `nsswitch.conf`.
- **Integration role**: Provides a potential fallback/local source for host data in the test root.
- **Risks**: In this work item, `hosts` in `nsswitch.conf` is set to `test1`, so this file may be intentionally bypassed; misunderstanding that could cause incorrect test expectations.
- **Study notes**: Presence of `test2` hostname while `nsswitch` says `hosts: test1` suggests this is part of backend-switch/reload validation.

## `sources/base-system/glibc/nss/tst-reload2.root/subdir/etc/nsswitch.conf`

- **Purpose**: NSS service routing config for the test environment.
- **Important symbols/configuration**:
  - `passwd: test2`
  - `group: files`
  - `hosts: test1`
- **Dependencies**: Requires NSS service modules/backends named `test1`/`test2` in the test harness; `group` depends on local `files` parsing of `etc/group`.
- **Integration role**: Central control point for which backend each database uses, enabling targeted reload/switch behavior testing in glibc NSS.
- **Risks**: Nonstandard backends (`test1`, `test2`) are test-only; if modules are missing or not reloaded correctly, lookups fail or silently differ from expected paths.
- **Study notes**: Mixed routing (`files` for group, custom modules for passwd/hosts) is useful to isolate reload effects per database and verify selective backend behavior.

