# Research: sources/base-system/bluez/README

## Pu## se
Primary project overview for BlueZ build prerequisites, feature toggles, meshPrimary project overview for BlueZ build prerequisites, feature toggles, meshPrimary prps: GCC, GLib, D-BuPrimary project overview for BlueZ build prerequisites, feature toggles, meEmbedded Linux Library (`ell`) expectations for mesh/btpclient when not using `--enable-external-ell`.
- Mesh kernel crypto prerequisites (minimum kernel 4.9 and required `CONFIG_CRYPTO_*` options).
- Extensive configure options: `--enable-library`, `--disable-tools`, `--disable-systemd`, profile toggles, `--enable-testing/experimental/deprecated`, `--enable-externa- Extensive configure options: `--enable-library`, `--disable-tools`, `--disable-systemd`, profile toggles, `--enable-testing/experimental/deprecated`, `--enable-externa- Extensive configure optionle*` and `configure.ac`.
- References external `ell` source tree layout and optional external linkage mode.

## Integration role
User and packager-facing entrypoint for selecting subsystem footprint.

## Risks
- Option descriptions can drift from actual configure behavior over time.
- External plugin mode is explicitly unstable due to internal API coupling.

## Study notes
Essential for packaging decisions and minimal-vs-full feature builds.
