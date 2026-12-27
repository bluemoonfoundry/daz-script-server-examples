/** Read-only handoff for an operator about to take over a Studio session. */
import { DazClient } from "@bluemoonfoundry/daz-ts";

const client = new DazClient();
if (typeof client.listScripts !== "function" || typeof client.dialog !== "function") {
  throw new Error("Build daz-ts from Script Server commit 96a1064 or a revision with registry and dialog helpers.");
}
const modal = await client.dialog();
if (modal.active) {
  console.log(`Studio is waiting at "${modal.title ?? "dialog"}". Review it in Studio.`);
  process.exitCode = 1;
} else {
  const scripts = await client.listScripts();
  console.log(JSON.stringify({ dialogActive: false, registeredScripts: scripts.map(s => s.name) }, null, 2));
}
