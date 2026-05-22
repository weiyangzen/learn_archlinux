# Research: sources/base-system/bluez/obexd/src/obex.conf

## Purpose
D-Bus policy configuration granting ownership and messaging rights for `org.bluez.obex`.

## Important symbols/config
- Root policy allows owning/sending to `org.bluez.obex` plus key interfaces (`Agent1`, `Client1`, `Session1`, `Transfer1`, `ObjectPush1`, `PhonebookAccess1`, `Synchronization1`, `MessageAccess1`, `Message1`).
- Default context policy allows sending to destination `org.bluez.obex`.

## Dependencies
- D-Bus daemon policy loading.

## Integration role
Security boundary for who may talk to OBEX daemon and on which interfaces.

## Risks
- Broad default send allowance to destination may be acceptable by design but should be audited against deployment threat model.

## Study notes
- Comment notes this file opens selective holes because baseline system policy denies by default.
