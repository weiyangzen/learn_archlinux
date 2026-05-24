# Research: sources/gaming/wine/dlls/inetcomm/internettransport.c

Source group: `group-018910-338a5c1d34ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/inetcomm/Makefile.in`
- **Purpose:** Build definition for `inetcomm.dll` in Wine.
- **Important symbols/configuration:** `MODULE=inetcomm.dll`, `IMPORTLIB=inetcomm`, `EXTRADEFS=-D_MIMEOLE_`, `EXTRADLLFLAGS=-Wb,--prefer-native`.
- **Dependencies:** Links against `uuid`, `urlmon`, `propsys`, `oleaut32`, `ole32`, `ws2_32`, `user32`, `advapi32`.
- **Integration role:** Pulls together transport (`smtp/pop3/imap`), MIME/message, protocol, IDL, and resource registration sources into one COM DLL.
- **Risks/study notes:** `--prefer-native` can change runtime behavior when native Windows `inetcomm` exists; keep this in mind when debugging cross-environment differences.

## `sources/gaming/wine/dlls/inetcomm/imaptransport.c`
- **Purpose:** `IIMAPTransport` COM object and class factory.
- **Important symbols/configuration:** `IMAPTransport` wraps shared `InternetTransport`; `CreateIMAPTransport`; `IMAPTransportCF_Create`.
- **Dependencies:** Heavy delegation to `InternetTransport_*`; uses `IIMAPCallback` and `ITransportCallback`.
- **Integration role:** Exposes IMAP transport CLSID/API surface via `DllGetClassObject`, but mostly as a skeletal implementation.
- **Risks/study notes:** Most IMAP operations are `E_NOTIMPL` (including `Disconnect` and mailbox/message commands), so COM creation works but functional IMAP behavior is largely missing.

## `sources/gaming/wine/dlls/inetcomm/inetcomm.idl`
- **Purpose:** Declares inetcomm coclasses/CLSIDs and threading model metadata.
- **Important symbols/configuration:** CLSIDs for `IMimeBody`, `IMimeMessage`, `ISMTPTransport`, `IPOP3Transport`, `IIMAPTransport`, `MimeHtmlProtocol`, etc.
- **Dependencies:** Ties class registration to interfaces in `mimeole.h`/URLMON protocol interfaces.
- **Integration role:** Source of COM registration/type metadata consumed by build and class factory routing.
- **Risks/study notes:** IDL lists classes beyond full implementation level; interface availability != feature completeness.

## `sources/gaming/wine/dlls/inetcomm/inetcomm.rc`
- **Purpose:** Resource script wiring registry script into DLL resources.
- **Important symbols/configuration:** `1 WINE_REGISTRY inetcomm.rgs`.
- **Dependencies:** Depends on `inetcomm.rgs` for protocol handler registration entries.
- **Integration role:** Enables `DllRegisterServer`/resource-based registration in Wine.
- **Risks/study notes:** Minimal file; all behavior derives from `.rgs`.

## `sources/gaming/wine/dlls/inetcomm/inetcomm.rgs`
- **Purpose:** Registry script for protocol handler registration.
- **Important symbols/configuration:** Registers `HKCR\PROTOCOLS\Handler\mhtml` with CLSID `{05300401-bcbc-11d0-85e3-00c04fd85ab4}`.
- **Dependencies:** Must match `MimeHtmlProtocol` coclass/CLSID from IDL and class factory.
- **Integration role:** Hooks `mhtml:` URLs into inetcomm protocol implementation.
- **Risks/study notes:** Only registers handler mapping; correctness still depends on `protocol.c` behavior.

## `sources/gaming/wine/dlls/inetcomm/inetcomm.spec`
- **Purpose:** Export table for `inetcomm.dll`.
- **Important symbols/configuration:** Exports transport creators, MIME helper APIs, COM entrypoints; many marked `stub`.
- **Dependencies:** Maps external ABI to implementations in `*_transport.c`, `mimeole.c`, `inetcomm_main.c`.
- **Integration role:** Defines what apps can import from Wine’s inetcomm at runtime.
- **Risks/study notes:** Large stub surface implies high API compatibility gaps; callers may succeed in loading but fail at runtime on unimplemented exports.

## `sources/gaming/wine/dlls/inetcomm/inetcomm_main.c`
- **Purpose:** DLL lifecycle + top-level class factory dispatch.
- **Important symbols/configuration:** `DllMain`, generic `cf` factory, `DllGetClassObject`.
- **Dependencies:** Registers socket window class via `InternetTransport_RegisterClass`, constructs global `IMimeInternational`.
- **Integration role:** Central COM activation router for SMTP/POP3/IMAP, MIME objects, and `MimeHtmlProtocol`.
- **Risks/study notes:** `DllMain` owns global initialization/teardown ordering; failures here block all inetcomm activation.

## `sources/gaming/wine/dlls/inetcomm/inetcomm_private.h`
- **Purpose:** Internal shared declarations across inetcomm sources.
- **Important symbols/configuration:** `InternetTransport` struct (vtable union, socket, callback, async state), transport/mime factory prototypes.
- **Dependencies:** Pulls `imnxport.h`, Winsock, COM headers; contract used by SMTP/POP3/IMAP and protocol/MIME layers.
- **Integration role:** Defines the common transport substrate and factory entrypoints.
- **Risks/study notes:** Vtable union and cast-heavy design is fragile if layout assumptions drift.

## `sources/gaming/wine/dlls/inetcomm/internettransport.c`
- **Purpose:** Base socket transport implementation for internet mail protocols.
- **Important symbols/configuration:** `InternetTransport_Connect/DropConnection/ReadLine/Write/DoCommand`, hidden window class `ThorConnWndClass`, `WSAAsyncSelect`-driven reads.
- **Dependencies:** Winsock2 + window message loop (`user32`) + callback interface `ITransportCallback`.
- **Integration role:** Shared I/O and status state machine used by POP3/SMTP/IMAP wrappers.
- **Risks/study notes:** Multiple async/TCP `FIXME`s (connect/send partially synchronous). Loop uses `for (ai_cur = ai; ai_cur; ai_cur = ai->ai_next)` which appears incorrect iterator advancement. Error handling paths are incomplete.

## `sources/gaming/wine/dlls/inetcomm/mimeintl.c`
- **Purpose:** Partial `IMimeInternational` implementation with charset/codepage services.
- **Important symbols/configuration:** `internat_impl`, charset cache list, `MimeOleGetInternat`, `MimeOleFindCharset`, `MimeOleGetCharsetInfo`.
- **Dependencies:** Uses `IMultiLanguage` (`mlang`) COM service for codepage/charset conversion.
- **Integration role:** Provides global/shared charset resolution and conversion support for MIME stack.
- **Risks/study notes:** Many methods remain stubs (`DecodeHeader`, `EncodeHeader`, RFC1522 helpers). Global singleton and CS-protected cache are functional but limited.

## `sources/gaming/wine/dlls/inetcomm/mimeole.c`
- **Purpose:** Core MIME OLE implementation: `IMimeBody`, `IMimeMessage`, `IMimeSecurity`, allocator, property schema, and helper exports.
- **Important symbols/configuration:** `default_props`, header parser (`parse_headers`), multipart tree builder (`create_sub_body`), decoding (`decode_base64`, `decode_qp`), exported creators (`MimeOleCreateMessage`, `MimeOleCreateSecurity`, `MimeOleGetAllocator`, etc.).
- **Dependencies:** COM streams, property variants, URLMON monikers, Wine list utilities, inetcomm private interfaces.
- **Integration role:** Backbone for MIME parsing/body access used directly and by `protocol.c` (`mhtml:` extraction).
- **Risks/study notes:** Broad partial implementation with many `E_NOTIMPL` methods. Header/property handling is pragmatic but incomplete. Some edge-case safety concerns exist around null assumptions and stream behavior; treat as compatibility-oriented, not full-fidelity MIME engine.

## `sources/gaming/wine/dlls/inetcomm/pop3transport.c`
- **Purpose:** POP3 transport implementation with command/response state machine and callbacks.
- **Important symbols/configuration:** `POP3Transport`, parser states (`STATE_*`), command handlers (`CommandUSER/PASS/STAT/UIDL/LIST/TOP/RETR/DELE/QUIT`), class factory.
- **Dependencies:** Built on `InternetTransport_*` async line reads and `IPOP3Callback` notifications.
- **Integration role:** Provides one of the few more complete protocol command flows in inetcomm; handles login and multiline response parsing.
- **Risks/study notes:** Significant unimplemented areas (`AUTH`, `MarkItem`, `IsState`). Callback flow for some multiline commands appears to emit duplicate terminal responses. Parsing is permissive/string-based and not hardened.

## `sources/gaming/wine/dlls/inetcomm/protocol.c`
- **Purpose:** `MimeHtmlProtocol` (`IInternetProtocol`/`IInternetProtocolInfo`) for `mhtml:` URL handling.
- **Important symbols/configuration:** `parse_mhtml_url`, async `IBindStatusCallback` collector, `on_mime_message_available`, `CombineUrl`.
- **Dependencies:** URLMON binding/monikers, inetcomm MIME message parser (`MimeMessage_create` + `IMimeMessage_Load`), protocol sink reporting.
- **Integration role:** Bridges URL binding and MIME body extraction so consumers can read inner MHTML parts as stream data.
- **Risks/study notes:** Known semantic shortcut: treats `!` and `!x-usc:` similarly (explicit FIXME). Protocol info methods are largely default/not implemented. Location matching is exact-string based and may miss normalized equivalents.

## `sources/gaming/wine/dlls/inetcomm/smtptransport.c`
- **Purpose:** SMTP transport implementation with connection handshake and send pipeline.
- **Important symbols/configuration:** `SMTPTransport`, response code mapping to `IXP_E_SMTP_*`, callbacks for banner/HELO-EHLO/MAIL/RCPT/DATA/message body, `SendMessage`.
- **Dependencies:** Uses shared `InternetTransport` and `ISMTPCallback`; relies on stream-based message payloads.
- **Integration role:** Main outgoing mail transport path exposed as `ISMTPTransport`/`ISMTPTransport2`.
- **Risks/study notes:** Several protocol-level and robustness gaps: many commands use `\n` instead of strict `\r\n`, message send path has TODOs (dot-stuffing, streaming), and multiple methods remain `E_NOTIMPL`. Potential memory-management issues should be reviewed in send-command construction paths.

