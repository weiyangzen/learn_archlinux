# Research: sources/base-system/systemd/test/integration-tests/TEST-30-ONCLOCKCHANGE/TEST-30-ONCLOCKCHANGE.units/systemd-timedated.service.d/watchdog.conf

Source group: `group-008975-dec32992210e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/integration-tests/TEST-30-ONCLOCKCHANGE/TEST-30-ONCLOCKCHANGE.units/systemd-timedated.service.d/watchdog.conf`

**Purpose**
- Provides a test-specific drop-in override for `systemd-timedated.service` in `TEST-30-ONCLOCKCHANGE`.
- Sets a finite watchdog timeout so the service is monitored during the integration scenario.

**Important symbols / configuration**
- `[Service]`: systemd service section in a unit drop-in.
- `WatchdogSec=10min`: tells systemd to expect watchdog keep-alive notifications within 10 minutes; otherwise systemd treats the service as unhealthy.

**Dependencies**
- Depends on systemd unit loading semantics for drop-ins (`*.service.d/*.conf`).
- Effective only if the base `systemd-timedated.service` supports/uses watchdog notification behavior (e.g., `sd_notify` watchdog pings).

**Integration role**
- Part of test fixture configuration for clock-change integration tests.
- Likely ensures test coverage includes watchdog behavior/tolerance when system time changes, without relying on default distro service settings.

**Risks / caveats**
- If the service does not emit watchdog notifications, this setting could trigger unintended restarts/failures in test runs.
- A 10-minute window is relatively long for fast feedback; failures may surface slowly.
- Behavior can differ if other drop-ins also modify watchdog/restart settings.

**Study notes**
- Compare with the base `systemd-timedated.service` unit to verify whether watchdog notifications are actually enabled in code path under test.
- Check sibling files in `TEST-30-ONCLOCKCHANGE.units/` for related timing/restart overrides that may interact with this timeout.

