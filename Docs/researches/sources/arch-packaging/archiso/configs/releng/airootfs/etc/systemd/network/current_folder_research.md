# Folder Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/network

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/network/20-ethernet.network`

- Status: `OK`
- Defines the default `systemd-networkd` policy for physical Ethernet interfaces in the ArchISO releng live environment. It enables automatic addressing and biases route selection so wired links are preferred over wirel...
- - `[Match]`

### `sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/network/20-wlan.network`

- Status: `OK`
- Defines default `systemd-networkd` behavior for Wi-Fi interfaces in the ArchISO releng environment, with DHCP-based connectivity and an intermediate route preference below Ethernet and above WWAN.
- - `[Match] Type=wlan`: scopes this profile to wireless LAN interfaces.

### `sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/network/20-wwan.network`

- Status: `OK`
- Configures mobile broadband (`wwan`) interfaces for ArchISO releng with DHCP and lowest route priority among the three default access types.
- - `[Match] Type=wwan`: applies to wireless wide-area/mobile interfaces.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
