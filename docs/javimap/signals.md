# Provider signals

I use these native IDs as research references for build 1.0.2.1. I require corroborated signatures and controlled tests before invoking a new provider.

| Signal | Native ID | Interpretation |
| --- | --- | --- |
| Collectible count | `0xB2C37E9607C2C225` | Count for an item key, with shared-slot caveats |
| Qualified integer stat | `0x37FD10C1898043D5` | Read only when the native reports success |
| Qualified Boolean stat | `0x518C0B70EE4A192D` | Require all necessary qualifiers |
| IPL active | `0xEF42C48328864646` | Preserve the full 64-bit hash and test streaming behavior |
| Discovery name | `0x84F88E65F88D0782` | Species or model discovery can differ from location completion |
| Content-location flags | `0x9F423A432B425A7F` | Candidate flag semantics need corroboration |

## Shared keys and titles

I use a title-level OR only when the marker represents the entire title. I keep distinct physical copies under review if a key is shared. Victor is my example of this ambiguity.

## Session state

I keep derived results session-only. I invalidate them on save changes and retain unknown when reads fail. Manual ticks remain independent.

## Discovery Watch coverage

I use Discovery Watch to collect natural identifier transitions and positions while validating these signals. It currently reads keyed collectible identifiers, card and style-magazine keys, weapon-variant stat tuples and weapon discovery names. State flags, burnt IPLs and multi-stat objectives remain disabled until I have a corroborated read-only ABI and controlled negative controls.

## Related research

- [Candidate inventory](candidates.md)
- [Leonida provider review](../leonida/index.md)
- [Validation checklist](../field-notes/validation.md)
