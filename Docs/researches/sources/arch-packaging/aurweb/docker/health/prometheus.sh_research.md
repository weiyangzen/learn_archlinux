# Research: sources/arch-packaging/aurweb/docker/health/prometheus.sh

## Purpose
HTTP status probe for Prometheus container by requesting `/status` on internal service address `prometheus:9090`.

## Important Symbols / Config
- Shebang: `#!/bin/sh`
- Command: `exec wget -q http://prometheus:9090/status -O /dev/null`
- POSIX shell compatible (`/bin/sh`) to match minimal Prometheus image environments.

## Dependencies
- Runtime binary: `wget`
- DNS/service alias resolution for host `prometheus` on Docker network.

## Integration Role
- Bound into compose healthcheck:
  - `services.prometheus.healthcheck.test: "sh /docker/health/prometheus.sh"`
- Script is bind-mounted into the Prometheus container from repo path.

## Risks
- Comment in compose notes uncertainty about best status endpoint; `/status` behavior may vary by version.
- Probe checks HTTP availability, not scrape target health or TSDB state.

## Study Notes
- Unlike other probes, this one targets a third-party image and is mounted in via volume.
- `exec` with quiet mode keeps logs clean for frequent checks.
