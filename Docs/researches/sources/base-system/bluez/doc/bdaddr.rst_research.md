# Research: sources/base-system/bluez/doc/bdaddr.rst

- Purpose: Man page for `bdaddr(1)`, a vendor-specific tool to query or set local Bluetooth controller BD_ADDR.
- Important symbols/config: CLI forms `-i <dev>`, `-r`, `-t`; optional `new_bdaddr`; optional OUI owner lookup via `/usr/share/misc/oui.txt`.
- Dependencies: Requires controller support for manufacturer-specific address programming (explicitly mentions Ericsson/CSR/TI/Zeevo/ST support tiers).
- Integration role: Low-level provisioning/diagnostics utility used outside normal D-Bus flows; useful in manufacturing, test, or hardware bring-up.
- Risks: Address rewrites are hardware-specific and can fail silently on unsupported chipsets; reset behavior differs between temporary/permanent modes.
- Study notes: Treat as hardware-focused tooling; verify reset path (`-r` soft reset vs physical replug) before assuming address activation.
