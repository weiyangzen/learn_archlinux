**Purpose**
OBEX PBAP client that selects phonebook repositories, lists entries, pulls individual/all vCards, and sequences async transfers.

**Important Symbols / Config**
- `PbapClient` with `Transfer` wrapper captures callback per transfer.
- Calls `PhonebookAccess1.Select`, `GetSize`, `List`, `Pull`, `PullAll` across predefined stores (`PB`, `ICH`, `OCH`, `MCH`, `CCH`, `SPD`, `FAV`).
- `flush_transfers()` delays next test step until outstanding transfers finish.

**Dependencies**
- Session bus `dbus`, GLib/GObject, local temp file reads/removals.

**Integration Role**
Multi-stage PBAP interoperability tester and example of batched transfer orchestration.

**Risks**
- Broad exception swallowing around file reads and list requests can hide protocol errors.
- Uses Python 2 print style in places.

**Study Notes**
Good model for chaining asynchronous OBEX operations through callback state.
