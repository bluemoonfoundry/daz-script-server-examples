# Contributing examples

Start with the decision or artifact an artist or developer needs. Give each example a directory, an entry point and a README. Link it under the matching workflow in the [catalog](README.md).

Document the plugin revision, SDK and language runtime, any extra dependencies, scene prerequisites, command and expected result. State whether a command works offline, reads Studio, changes the scene, renders, or requires another application. Distinguish paths on the Studio host from files written on the client.

Check against the v2.20.0 release source and the development revision listed in [Feature coverage and compatibility](docs/VERIFICATION.md). If a new example requires an unreleased method, name the first revision you verified and explain how to install that SDK. Exercise offline modes first, then use a working scene for visual verification. Record external steps that still need acceptance.
