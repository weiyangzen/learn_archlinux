# Research: sources/base-system/acl/libacl/__acl_to_xattr.h

## Purpose
Private prototype for ACL-to-xattr serializer.

## Important symbols/config
- `char *__acl_to_xattr(const acl_obj *acl_obj_p, size_t *size);`

## Dependencies
- Internal `acl_obj` type and `size_t`.

## Integration role
Shared include for setter APIs to avoid repeating serializer declaration.

## Risks
- No include guard in this fragment; depends on include context discipline.

## Study notes
Keeping this private prevents exposing Linux xattr encoding details in public API headers.
