# Research: sources/base-system/bluez/.github/workflows/sync.yml

## Purpose
Continuously mirrors upstream repositories and synchronizes Patchwork/PR state.

## Important Symbols and Config
- Schedule: every 5 minutes (`*/5 * * * *`).
- Jobs:
  - `bluez`: syncs kernel.org BlueZ `master` to `bluez/bluez` `master`.
  - `bluetooth-next`: after `bluez`, syncs `bluetooth-next.git` to `bluez/bluetooth-next` with `for_upstream_branch: for-upstream`.
  - `patchwork`: after `bluez`, runs `bluez/action-ci@main` tasks `cleanup` and `patchwork`.
- Actions used:
  - `actions/checkout@v2` and `@v3`.
  - `bluez/action-sync-repo@master`.
  - `bluez/action-ci@main`.
- Secrets:
  - `ACTION_TOKEN`, `EMAIL_TOKEN`, `PATCHWORK_TOKEN`, `PATCHWORK_USER`.

## Dependencies
- Upstream kernel.org Git endpoints.
- BlueZ custom sync and CI actions.
- Patchwork credentials/tokens.

## Integration Role
Backbone automation for repository mirroring and downstream workflow maintenance; keeps GitHub mirrors and patch intake status aligned with upstream development cadence.

## Risks
- Very frequent schedule can amplify failures/rate-limit impacts.
- Uses moving refs (`@master`, `@main`) across critical sync actions.
- High-privilege automation tied to multiple secrets and external endpoints.

## Study Notes
This workflow is operationally critical. Any outage or credential issue likely affects mirror freshness and patch processing visibility quickly.
