# Research: sources/base-system/bluez/.github/workflows/ci.yml

## Purpose
Runs primary pull-request CI via a BlueZ-maintained composite/action pipeline.

## Important Symbols and Config
- Event: PR lifecycle subset `opened`, `synchronize`, `reopened`.
- Permissions:
  - `checks: write`
  - `pull-requests: write`
- Checkout:
  - `actions/checkout@v3`
  - custom path `src/src`.
- CI execution:
  - `uses: bluez/action-ci@main`
  - inputs: `task: ci`, `base_folder: src`, `space: user`.
- Secrets:
  - `ACTION_TOKEN`, `EMAIL_TOKEN`, `PATCHWORK_TOKEN`, `PATCHWORK_USER`.

## Dependencies
- BlueZ external action `bluez/action-ci@main`.
- PR permissions for check/report integration.

## Integration Role
Central PR validation entrypoint; delegates implementation details to BlueZ shared CI action, likely ensuring consistency across related repos.

## Risks
- Uses moving `@main` action ref.
- Nonstandard checkout path (`src/src`) is brittle if action assumptions change.
- Multiple privileged secrets available to CI action.

## Study Notes
Most CI behavior is abstracted away. To understand test matrix/content, inspect `bluez/action-ci` task `ci` implementation.
