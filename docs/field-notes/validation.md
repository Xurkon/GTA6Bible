# Validation checklist

I use this checklist for each proposed automatic progress mapping.

## Before a preview

- I confirm the game build and native signatures.
- I review the isolated preview and preserve progress and settings.
- I obtain approval before installing anything and make backups with the game closed.
- I check that failed reads remain unknown and manual ticks remain intact.

## Controlled observation

| Check | Expected evidence |
| --- | --- |
| Known completed | A valid positive read |
| Known incomplete | A valid zero or false read |
| Natural pickup | A 0→1 transition for the intended key |
| Untouched sibling | No change |
| Distance | Result remains meaningful outside the immediate area |
| Save reload | Result matches the reloaded save |
| Earlier save | Derived state invalidates and reflects the earlier save |
| Loading or invalid key | Unknown, with no automatic tick |

## Promotion

I promote only the individual mapping supported by the evidence. I record the build, provider, key, controls and limitations. I keep aggregate counts and proximity out of the promotion decision.

[Evidence standards](evidence.md) explain the distinction between candidate and verified results.
