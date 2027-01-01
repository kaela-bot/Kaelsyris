# Kaelsyris

**Kaelsyris** is an independently maintained rebrand/fork of an open-source YouTube Music client.

This project is customized under the Kaelsyris identity. Existing functionality and upstream components remain subject to their original licenses.

## Upstream attribution

This project is derived from Metrolist:
- Upstream repository: https://github.com/MetrolistGroup/Metrolist
- Original license and copyright notices are retained in this source tree.

Please consult `LICENSE` and the original notices before redistributing builds.

## Current rebrand scope

- Product display name: Kaelsyris
- Android application ID: `com.kaelsyris.music`
- Gradle root project: `Kaelsyris`
- User-facing app strings updated to Kaelsyris where they refer to the current app.
- Casting and operating-system service display identities updated where safe.

## Important implementation note

Internal Kotlin package names and upstream class identifiers (including `com.metrolist...`) are intentionally retained for this rebranding pass. Renaming those namespaces globally would require a coordinated source, manifest, dependency, migration, and build-system refactor. They are not the app's public display name.

## Build status

The source archive has been rebranded, but an APK build has not yet been verified. Use Android Studio or the included Gradle wrapper to build and test the Android app.
