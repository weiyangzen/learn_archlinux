# Research: sources/arch-packaging/packages/filesystem/host.conf

## Purpose
Legacy resolver behavior config (`/etc/host.conf`).

## Important symbols/config
- Sets `multi on` with explanatory comments.

## Dependencies
- Read by glibc resolver components honoring `host.conf`.

## Integration role
Defines conservative resolver default while modern lookup policy mainly lives in `nsswitch.conf`.

## Risks
- Over-customization can produce unexpected DNS/host lookup behavior.

## Study notes
- Included as backup and factory template for repair/reset workflows.
