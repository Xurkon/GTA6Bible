# Evidence standards

I distinguish a source reference, a candidate mapping and a verified live result.

| Evidence | What I can conclude |
| --- | --- |
| Native catalog entry | The build lists a native. Its name alone does not establish semantics or argument types. |
| Source call site | A script references the native in a particular context. It may never run during a pickup. |
| Spatial match | A placement is worth reviewing. Proximity cannot certify identity. |
| Shared count | A collection slot may have changed. I cannot assign that change to a physical copy. |
| Controlled transition | I can consider promotion after a 0→1 change, unaffected controls, distance checks and save-reload persistence. |

## Failed reads

I retain an unknown state when a read fails, loading is in progress or a needed object is unavailable. I preserve manual ticks independently of derived session state.

## Sharing

I publish conclusions and reproducible methods after reviewing provenance. I keep raw game data, private paths and personal evidence in local storage.
