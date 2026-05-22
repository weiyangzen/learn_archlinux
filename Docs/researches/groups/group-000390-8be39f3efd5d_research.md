# Group Research Trace: `group-000390-8be39f3efd5d`

## Scope summary
This group covers two ASCII-armored OpenPGP public key files under `sources/arch-packaging/packages/arch-install-scripts/keys/pgp/`. Both files function as repository-vendored trust artifacts for package/signature verification workflows in the `arch-install-scripts` packaging context.

## Group-level observations
- Both inputs are text `PGP public key block` files and were fully read.
- Key material includes operational security metadata (UID lifecycle, subkey role separation, revocations, and expiry states).
- Maintenance risk is mostly trust drift: upstream key rotation/expiry changes vs. static repository copies.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/packages/arch-install-scripts/keys/pgp/BD27B07A5EF45C2ADAF70E0484818A6819AF4A9B.asc_research.md`
- `Docs/researches/sources/arch-packaging/packages/arch-install-scripts/keys/pgp/C100346676634E80C940FB9E9C02FF419FECBE16.asc_research.md`
