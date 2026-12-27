/** Block two actors at their marks and plan the camera cuts for three dialogue beats. */
import {
  applyCoverage, DazScene, DialogueBeat, LineOfAction, shotLibrary, Vec3,
} from "@bluemoonfoundry/daz-ts";

const args = process.argv.slice(2);
if (args.length && !(args.length === 1 && args[0] === "--place-cameras")) {
  throw new Error("Usage: node dialogue.ts [--place-cameras]");
}

// Root positions in DAZ centimetres. Match these marks to your blocking.
const marks = { Jo: new Vec3(-65, 0, 0), Lee: new Vec3(65, 0, 0) };
const line = new LineOfAction("Jo", "Lee", marks.Jo, marks.Lee);
const beats = [
  new DialogueBeat("Jo", 0, 47, "The ferry leaves at dusk."),
  new DialogueBeat("Lee", 48, 79, "Then why is it still here?"),
  new DialogueBeat("Jo", 80, 119, "Someone is missing."),
];
const plan = shotLibrary.conversation(line, beats, { establishFrames: 16 });
const notes = shotLibrary.checkPlan(plan, marks);
console.log(JSON.stringify({ coverage: plan.toDict(), continuity: notes }, null, 2));

if (args.includes("--place-cameras")) {
  const cameras = await applyCoverage(new DazScene(), plan, { subjects: marks });
  console.error(`Placed ${cameras.size} cameras. Review their framing in Studio.`);
}
