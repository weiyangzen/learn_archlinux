# Research: sources/base-system/bluez/lib/bluetooth/bluetooth.h

## Purpose
Defines foundational Bluetooth userspace constants, socket options, types, endian/unaligned helpers, and public utility function prototypes used by BlueZ libraries and applications.

## Important Symbols / Config
- Protocol and socket levels: `BTPROTO_*`, `SOL_*`, `SOL_BLUETOOTH`.
- Generic Bluetooth socket options and structs: `BT_SECURITY`, `bt_security`; `BT_POWER`, `bt_power`; `BT_VOICE`, `bt_voice`; `BT_PHY`; `BT_MODE`; packet status constants.
- ISO QoS API surface: `bt_iso_io_qos`, `bt_iso_ucast_qos`, `bt_iso_bcast_qos`, `bt_iso_base`, `bt_iso_qos`, `BT_ISO_*` constants.
- Codec transport structs: `bt_codec`, `bt_codecs` (packed, flexible-array based).
- Byte-order macros/functions: `htobs`, `btohs`, `bt_get_le*`, `bt_put_be*`, etc.
- Unaligned access helpers: `bt_get_unaligned`, `bt_put_unaligned`.
- Core address type and helpers: `bdaddr_t`, `BDADDR_ANY/ALL/LOCAL`, inline `bacmp`, `bacpy`.
- Utility function declarations: address conversion, print wrappers, alloc wrappers, `bt_error`, `bt_compidtostr`.
- Wide integer helpers: `uint24_t`, `uint128_t`, `ntoh64`, `ntoh128`, `btoh128`.

## Dependencies
- Standard headers: `stdio.h`, `stdint.h`, `string.h`, `endian.h`, `byteswap.h`, `netinet/in.h`.
- Portable C/C++ guard via `extern "C"`.

## Integration Role
- Central ABI contract for BlueZ userland code.
- Shared by protocol-specific headers (`hci.h`, `bnep.h`, etc.) and by implementation files (`bluetooth.c`, `hci.c`).
- Provides cross-endian, cross-arch safety primitives that prevent duplicated conversion logic.

## Risks
- Packed/flexible-array structures require strict length validation by callers to avoid overreads/writes.
- Endianness macros depend on compiler/system-provided byte-order macros; nonstandard environments may break build.
- Unaligned access macros rely on compiler extensions (`__extension__`, GCC-style packed semantics).

## Study Notes
- Header mixes legacy BR/EDR and newer LE/ISO features; this is a long-lived compatibility surface.
- `BT_CONNECTED = 1` aligns with TCP established state semantics for network stack compatibility.
