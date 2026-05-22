# Research: sources/arch-packaging/packages/filesystem/hosts

## Purpose
Default static hostname mapping file.

## Important symbols/config
- Maps `127.0.0.1` and `::1` to `localhost`.

## Dependencies
- Queried through NSS `hosts:` chain (`mymachines resolve files myhostname dns`).

## Integration role
Guarantees loopback hostname resolution even without DNS/network.

## Risks
- Incorrect edits can break local networking assumptions for many services.

## Study notes
- Minimal by design; host-specific names are expected to be added by admins or tools.
