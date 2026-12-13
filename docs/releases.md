# Release notes · CloudShelf 1.2.0

**Released 8 December 2026** · Sample release

## New in this release

The **People with access** panel now distinguish direct grants from inherited folder access. Open **Share** to check where a reviewer obtained access.

## API migration

The default page size changed from 100 to 50. A client that reads only the first response may now omit files in folders with 51–100 entries. Follow [the cursor](api-guide.md) until it is null. The maximum explicit page size remains 100.

## Fixed

The web app now clears **Pending** after a successful reconnect. Previously, the status could remain visible until the user refreshed the folder.

## Known issue

A renamed file can appear under its prevoius name in search for up to one minute. Open the parent folder to verify the current name before renaming it again.

## Related topics

- [Check an integration before upgrading](release-notes/upgrade.md)
- [Verify the release after rollout](release-notes/smoke-test.md)
