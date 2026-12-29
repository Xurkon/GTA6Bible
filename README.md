# GTA6Bible

A connected field guide to GTA VI modding research. The site brings together
evidence standards, JaviMap investigations, Leonida provider reviews and
read-only research methods.

## Build and publishing

I build the library with MkDocs Material. GitHub Actions validates the site
and publishes it through the manually triggered Pages workflow.

I keep source evidence and personal information outside the published library.

## Site performance

The build removes source maps from the published artifact and reports the
compressed search index size. A 3 MiB compressed index budget fails the build
when exceeded. Review the index as the library grows and split search into
separate collections if it approaches the budget. Keep raw research archives
outside docs and avoid embedding large datasets in pages.
