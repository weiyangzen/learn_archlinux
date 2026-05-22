# sources/base-system/bluez/peripheral/gatt.c

- Purpose: LE ATT/GATT server endpoint that accepts L2CAP ATT connections, hosts local services, and builds a peer GATT client for discovery/service-changed handling.
- Important symbols/config:
  - Runtime globals: `att_fd`, `conn_list`, `gatt_db`, `gatt_cache`.
  - Identity inputs: `gatt_set_static_address()`, `gatt_set_device_name()`.
  - Connection object: `struct gatt_conn` (`bt_att`, `bt_gatt_server`, `bt_gatt_client`).
  - Local DB population: GAP service (`0x1800`, Device Name characteristic), Device Information service (`0x180A`).
  - Server lifecycle: `gatt_server_start()` creates/binds/listens socket on `BT_ATT_CID`; `gatt_server_stop()` tears down fd, queue, and DBs.
- Dependencies:
  - BlueZ shared layers: `att`, `gatt-db`, `gatt-server`, `gatt-client`, `queue`, `mainloop`.
  - Linux Bluetooth sockets (`PF_BLUETOOTH`, `BTPROTO_L2CAP`, LE random address bind).
- Integration role:
  - Started by `gap.c` after adapter settings/name/static address are pushed; provides runtime data-plane for BLE clients.
- Risks:
  - Bug in `gatt_conn_new()`: after creating client, null-check mistakenly tests `conn->gatt` instead of `conn->client`.
  - Possible length mismatch: `gatt_set_device_name()` stores 20-byte buffer but accepts caller-provided `len`; read callback may expose out-of-bounds data if `len > 20`.
  - Minimal ATT socket backlog (`listen(..., 1)`) limits concurrent connection acceptance.
- Study notes:
  - DB cache (`gatt_cache`) is used for local `bt_gatt_client` peer discovery callbacks, not for persistent storage.
