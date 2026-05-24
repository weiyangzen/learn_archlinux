# Folder Research: sources/base-system/bluez/obexd/plugins

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 20
- Recursive files: 20
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/obexd/plugins/bluetooth.c`

- Status: `OK`
- Implements the OBEX transport driver for Bluetooth and bridges OBEX service drivers to BlueZ `org.bluez.ProfileManager1` via D-Bus `Profile1` objects.
- - `struct bluetooth_profile`: maps one OBEX service driver to one Profile1 export path.

### `sources/base-system/bluez/obexd/plugins/filesystem.c`

- Status: `OK`
- Provides generic filesystem-backed MIME handlers used by multiple OBEX services: regular file I/O, folder listing XML generation, and capability object handling.
- - `verify_path()`: security gate to keep paths under `obex_option_root_folder()` unless symlinks are enabled.

### `sources/base-system/bluez/obexd/plugins/filesystem.h`

- Status: `OK`
- Declares shared helpers from `filesystem.c` used by service plugins.
- - `ssize_t string_read(void *object, void *buf, size_t count);`

### `sources/base-system/bluez/obexd/plugins/ftp.c`

- Status: `OK`
- Implements OBEX File Transfer Profile (FTP) server behavior: GET/PUT/SETPATH/ACTION over a filesystem-backed folder context.
- - `struct ftp_session`: holds `obex_session`, transfer object, current folder.

### `sources/base-system/bluez/obexd/plugins/ftp.h`

- Status: `OK`
- Public function declarations for FTP plugin operations, enabling wrappers (notably PCSuite) to delegate behavior.
- - Session lifecycle: `ftp_connect`, `ftp_disconnect`.

### `sources/base-system/bluez/obexd/plugins/irmc.c`

- Status: `OK`
- Implements IrMC Sync server behavior on top of phonebook backend and synthetic resources (`devinfo`, logs, and vCard aggregates).
- - `struct irmc_session`: keeps app params, cached strings, backend request, and generated response buffer.

### `sources/base-system/bluez/obexd/plugins/mas.c`

- Status: `OK`
- Implements MAP Message Access Server (MAS): folder listing, message listing retrieval, message fetch, status updates, inbox update, and notification registration surfaces.
- - `struct mas_session`: request state, backend handle, in/out app-params, output buffer, completion flags.

### `sources/base-system/bluez/obexd/plugins/messages-dummy.c`

- Status: `OK`
- Filesystem-backed dummy MAP backend for testing: folder traversal, message listing parsing from `mlisting.xml`, and full message retrieval from files.
- - `root_folder` from `MAP_ROOT` env or `$HOME/map-messages`.

### `sources/base-system/bluez/obexd/plugins/messages-tracker.c`

- Status: `OK`
- Alternative MAP backend skeleton using an in-memory folder tree model intended for Tracker-driven messaging data.
- - `struct message_folder` tree rooted at `/` with `/telecom/msg/{inbox,sent,deleted}`.

### `sources/base-system/bluez/obexd/plugins/messages.h`

- Status: `OK`
- Defines MAP backend interface contract used by MAS plugin, including data structures, property bitmasks, callback signatures, and async semantics.
- - Property mask constants `PMASK_*` used for message-listing field presence.

### `sources/base-system/bluez/obexd/plugins/opp.c`

- Status: `OK`
- Implements OBEX Object Push Profile (OPP) server for inbound object transfer and simple outbound vCard retrieval.
- - `opp_chkput()`: authorization flow, filename validation, stream start, transfer signaling.

### `sources/base-system/bluez/obexd/plugins/pbap.c`

- Status: `OK`
- Implements PBAP server core (PullPhoneBook, PullvCardListing, PullvCardEntry, SetPath) and mediates between OBEX requests and pluggable phonebook backends.
- - `struct pbap_session`: current virtual folder, parsed app params, contact cache, active object.

### `sources/base-system/bluez/obexd/plugins/pcsuite.c`

- Status: `OK`
- Implements Nokia PC Suite OBEX service by wrapping FTP behavior and adding backup-file operations mediated over D-Bus.
- - `pcsuite_connect()`: delegates to `ftp_connect()`, then enforces single-session lock via `~/.pcsuite` file.

### `sources/base-system/bluez/obexd/plugins/phonebook-dummy.c`

- Status: `OK`
- Filesystem-based PBAP backend using local `.vcf` files and libical/vobject parsing to provide pull/get-entry/cache APIs.
- - `root_folder` defaults to `$HOME/phonebook`.

### `sources/base-system/bluez/obexd/plugins/phonebook-ebook.c`

- Status: `OK`
- PBAP backend implementation backed by Evolution Data Server (`libebook`), serving contacts from default address book.
- - Global EDS handles: `registry`, `address_book`, `book_client`.

### `sources/base-system/bluez/obexd/plugins/phonebook-tracker.c`

- Status: `OK`
- Large PBAP backend using Tracker SPARQL to serve contacts and call-history folders, including chunked vCard generation and cache building.
- - Extensive SPARQL query templates for contacts, call logs, counts, and URI-specific retrieval.

### `sources/base-system/bluez/obexd/plugins/phonebook.h`

- Status: `OK`
- Defines PBAP backend interface and shared constants for phonebook virtual filesystem paths, app-parameter schema, and callback contracts.
- - Path constants for PBAP folders/files (`PB_CONTACTS`, `PB_CALLS_*`, `PB_DEVINFO`, etc.).

### `sources/base-system/bluez/obexd/plugins/syncevolution.c`

- Status: `OK`
- Implements SyncML OBEX service adapter that proxies data exchange to SyncEvolution over D-Bus.
- - Service identity: custom UUID, channel `19`, SyncML target bytes.

### `sources/base-system/bluez/obexd/plugins/vcard.c`

- Status: `OK`
- Formats in-memory contact structures into PBAP/IrMC-compliant vCard text (2.1/3.0), including escaping, quoted-printable encoding, field filtering, and call-datetime extension.
- - Comprehensive filter bit constants (`FILTER_*`) matching PBAP vCard attribute mask bits.

### `sources/base-system/bluez/obexd/plugins/vcard.h`

- Status: `OK`
- Declares contact data model and serializer/free APIs used by PBAP backends and vCard generation code.
- - Enums for number/address/call categories:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
