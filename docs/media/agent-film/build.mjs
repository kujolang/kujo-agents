import { plan } from "./timeline.mjs";
import { createHash } from "node:crypto";
import { readFileSync, writeFileSync } from "node:fs";
const read = (p) => readFileSync("../../../" + p, "utf8");
const json = (p) => JSON.parse(read(p));
// Scene ordering uses the exact 1.5.1 registry positions. Reject changes before regenerating.
if (
  createHash("sha256").update(read("agent-registry.json")).digest("hex") !==
  "c159ecf101171e49a5cb79f5990808fdee955580877074972795779c894b221d"
)
  throw Error("Review the new registry before rebuilding the roster");
const { agents } = json("agent-registry.json");
const rows = (p) =>
  read(p)
    .split("\n")
    .filter((s) => s.startsWith("|"))
    .map((s) => s.split("|").map((x) => x.trim()));
const chain = "chain-of-command/00-tool-agent-map.md",
  web = "webops/webops-catalog.json",
  pub = "publishing-house/00-tool-workflow-map.md",
  video = "videoops/videoops-catalog.json";
const tools =
  "AI SDK,Spec,PatchBrief,Scent,Kujo runtime,Kennel,Kujo Docs,SiteKit,Dispatch,Agents SDK,Intake,Muzzle,Spec,Tribunal,Eval,RunLedger,ShipCheck,Scout,Concord,Kujo Doctor,Fence,RunLedger,Spec,Agents SDK,Workcell,Kennel,Dispatch,Lens".split(
    ",",
  );
const pairs = agents.map(({ name, path }, i) => {
  read(path + "/AGENT.md");
  read(path + "/SKILL.md");
  let tool;
  if (i < 28) {
    tool = tools[i];
    if (!rows(chain).some((r) => r[1] === tool && r[4]?.includes(name)))
      throw Error(name);
  } else if (i < 56)
    tool = json(web).agents.find((a) => a.agent === name).primary_tools[0];
  else if (i < 79) {
    const allowed = rows(pub)
      .find((r) => r[1] === name)[2]
      .split(", ");
    tool =
      {
        60: "BluePencil",
        63: "StoryDesk",
        64: "GalleyPack",
        65: "Dossier",
        66: "StoryDesk",
        70: "Dossier",
        72: "ReaderSignal",
        73: "VersionSeal",
        74: "PressWire",
      }[i] ?? allowed[0];
    if (!allowed.includes(tool)) throw Error(name);
  } else {
    tool = [
      "Dispatch",
      "Spec",
      "VideoOps Media",
      "FFmpeg",
      "HyperFrames",
      "VideoOps Review",
    ][i - 79];
    if (
      !json(video)
        .agents.find((a) => a.name === name)
        .tools.includes(tool)
    )
      throw Error(name);
  }
  return [name, tool];
});
const chapters = [],
  seen = [];
let section, source;
function factory(group, ref, title, repo, revision, focus, lines, note) {
  section = group;
  source = ref;
  chapters.push({
    section,
    title,
    focus,
    lines,
    note,
    seconds: repo === "product-launch" ? 6 : 5,
    source:
      "https://github.com/kujolang/" +
      repo +
      "-factory/blob/" +
      revision +
      "/README.md",
  });
}
function team(title, ids, note) {
  seen.push(...ids);
  chapters.push({
    section,
    title,
    roles: ids.map((i) => pairs[i]),
    lines: [title],
    note,
    seconds: 4,
    source,
  });
}
factory(
  "CHAIN OF COMMAND   /   28 ROLES",
  chain,
  "Software Factory",
  "software",
  "8c9d6bc",
  "Build",
  [
    "Dispatch routes the work.",
    "Workcell runs the code.",
    "Reviewers check the result.",
  ],
  "Replay the evidence on the Factory Floor.",
);
team(
  "Who decides what to build?",
  [8, 1, 13, 17, 23, 18, 12],
  "Turn a mission into a plan with acceptance criteria.",
);
team(
  "From spec to working code",
  [22, 4, 0, 7, 9, 25, 6],
  "Give each developer a defined piece of the build.",
);
team(
  "The independent checks",
  [2, 20, 14, 24, 27, 5, 11],
  "Review the patch, run tests and inspect the interface.",
);
team(
  "What changed? Can it ship?",
  [26, 10, 3, 19, 15, 21, 16],
  "Follow the receipts back to the work.",
);
factory(
  "WEBOPS   /   28 ROLES",
  web,
  "WebOps Factory",
  "webops",
  "b6e6f57",
  "Repair",
  [
    "Inspect a site copy.",
    "Apply scoped repairs.",
    "Compare before and after.",
  ],
  "You review the patch. The original site stays untouched.",
);
team(
  "Where are readers looking?",
  [28, 29, 30, 31, 32, 34, 37],
  "Find gaps between search demand and site coverage.",
);
team(
  "Which pages still earn a place?",
  [38, 39, 40, 41, 42, 43, 52],
  "Trace stale claims, competing pages and missing links.",
);
team(
  "What breaks the visit?",
  [44, 45, 46, 47, 48, 49, 36],
  "Check the path from markup to a usable page.",
);
team(
  "Can people find the fix?",
  [33, 35, 50, 51, 53, 54, 55],
  "Submission and distribution require permission.",
);
factory(
  "PUBLISHING HOUSE   /   23 ROLES",
  pub,
  "Publishing House Factory",
  "publishing-house",
  "639b6c3",
  "Write",
  [
    "Start with a sourced brief.",
    "Trace claims to excerpts.",
    "Review the exact draft.",
  ],
  "Open a station to inspect its editorial handoff.",
);
team(
  "Who sets the editorial brief?",
  [56, 57, 58, 59, 60, 61],
  "Choose the audience, angle and evidence.",
);
team(
  "One idea, several formats",
  [62, 63, 64, 65, 66, 67],
  "Commission the story and pair the copy with artwork.",
);
team(
  "Who challenges the draft?",
  [68, 69, 70, 71, 72, 73],
  "Separate the writer from the reviewer.",
);
team(
  "Where does the story go?",
  [74, 75, 76, 77, 78],
  "A prepared campaign still needs approval to publish.",
);
factory(
  "VIDEOOPS   /   6 ROLES",
  video,
  "VideoOps Factory",
  "videoops",
  "a2fa046",
  "Direct",
  ["Register the assets.", "Edit in HyperFrames.", "Inspect the render."],
  "Follow the handoffs from brief to review cut.",
);
team(
  "Who gets the final cut?",
  [79, 80, 81, 82, 83, 84],
  "The editor hands the cut to an independent critic.",
);
factory(
  "CROSS-TEAM HANDOFFS",
  null,
  "Product Launch Factory",
  "product-launch",
  "6354079",
  "Launch",
  [
    "One brief across teams.",
    "Site, article and video.",
    "Newsletter and social posts.",
  ],
  "Inspect the launch package before you approve it.",
);
if (new Set(seen).size !== 85 || seen.length !== agents.length)
  throw Error("Roster drift");
const story = {
  kind: "release",
  music: "auto",
  tool: "AGENTS",
  category: "KUJO   /   PROGRAMMING LANGUAGE",
  hook: ["THE CODE IS READY.", "WHO HANDLES ", "THE LAUNCH?"],
  intro: "85 agent roles. Four teams.",
  detail: "5 FACTORIES   /   YOU CONTROL APPROVALS",
  closing: "Kujo",
  url: "agents.kujolang.ai",
  sources: [
    "agent-registry.json",
    "README.md",
    ...new Set(chapters.map((c) => c.source)),
  ],
  chapters,
};
writeFileSync("story.json", JSON.stringify(story, null, 2) + "\n");

const timing = plan(story);
const index = [
  "# Kujo Agents",
  "",
  "[Watch the 90-second film](film.mp4) · [ElevenLabs v4 transcript](transcript.txt) · [Timed cues](script.json) · [Final captions](captions.srt) · [Explore the agents](https://agents.kujolang.ai/)",
  "",
  "These are reusable role contracts. Each row shows one example tool. Factories select roles by task and permissions. The roster shows the broader catalog, including roles outside the default factory routes.",
  "",
];
for (const [i, c] of chapters.entries()) {
  const time = new Date(timing.starts[i + 2] * 1000)
    .toISOString()
    .slice(14, 21);
  if (!c.roles) {
    index.push(
      "## " + time + " · [" + c.title + "](" + c.source + ")",
      "",
      c.section,
      "",
      c.lines.join(" ") + " " + c.note,
      "",
    );
    continue;
  }
  index.push(
    "### " + time + " · " + c.title,
    "",
    "Agent | [Tool example](../../../" + c.source + ")",
    "---|---",
  );
  for (const [name, tool] of c.roles) {
    const a = agents.find((a) => a.name === name);
    index.push("[" + name + "](../../../" + a.path + "/AGENT.md) | " + tool);
  }
  index.push("");
}
index.push(
  "## Production",
  "",
  "Built from Kujo Agents 1.5.1 with the Kujo dither-proof template, original site mark, Departure Mono and the [agent platform hero](https://agents.kujolang.ai/assets/images/agent-development-platform.webp). Original instrumental score generated with Sound and mastered for this film. Narrated by ElevenLabs stock Brian with eleven_v4. The final subtitles follow the recorded takes. Run `node narrate.mjs --plan` for the planned timings and plain text.",
  "",
  "Use Node 26 and FFmpeg with libx264 and AAC. In this directory run `npm ci`, `node build.mjs`, `node brief.mjs` and `node film.mjs preview`. Check the previews and move the existing film.mp4 aside before running `bash render.sh`. Without voice.json the renderer produces an instrumental cut. For narration, copy script.json to voice.json and reuse local takes. Generating missing takes with `node narrate.mjs --allow-tts` requires authorized ElevenLabs credits. The original instrumental is available at commit 3179629.",
  "",
);
writeFileSync("README.md", index.join("\n"));
