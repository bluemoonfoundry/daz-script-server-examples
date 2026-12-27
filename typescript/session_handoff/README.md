# Check an operator handoff

**Compatibility** — Requires daz-ts built from `96a1064` for `dialog()` and `listScripts()`. The release and checkout both identify as 0.4.1. Node.js 22.18+.

Before taking over a session, check whether Studio is waiting for someone to answer a dialog. If one is active the example prints its title and exits with code 1. Otherwise it lists registered script names as JSON. Both operations are read-only.

Build the SDK in a Script Server checkout at `96a1064`:

```sh
cd ../daz-script-server/daz-ts
npm ci
npm run build
npm pack
```

Back at the **examples repository root**, install that tarball for the example and run the handoff:

```sh
npm install --prefix typescript --no-save ../daz-script-server/daz-ts/bluemoonfoundry-daz-ts-0.4.1.tgz
node typescript/session_handoff/session.ts
```

The v2.20.0 plugin already serves these routes. Its bundled TypeScript SDK lacks the two client methods.
