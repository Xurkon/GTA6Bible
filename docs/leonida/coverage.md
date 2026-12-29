# Coverage and limitations

I reviewed the provider behavior in the local Leonida source. These observations describe source behavior and do not certify JaviMap markers.

| Area | Finding | Remaining question |
| --- | --- | --- |
| Style magazines | Exact keys and 45 mutual spatial candidates within 5 m | Does each key transition and persist independently? |
| Cards | Per-item counts are available | Can two physical copies sharing one key be distinguished? |
| Stunts | Qualified completion stats are used | Does the marker match the correct launch geometry? |
| Labs | Burnt IPL hashes are checked | Does the result remain meaningful when distant? |
| Animals and vehicles | Discovery names are queried | Is the task discovery or a specific location? |
| Category totals | Counts can be read | Which individual marker, if any, changed? |

## Inference

I found source logic that can associate a count increment with a nearby marker. I treat this as an inference. Multiple nearby candidates, save changes and delayed updates can make the assignment ambiguous.

## Related work

I use [JaviMap's candidate inventory](../javimap/candidates.md) to prioritize controlled tests and the [validation checklist](../field-notes/validation.md) to record results.
