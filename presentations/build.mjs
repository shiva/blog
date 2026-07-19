// Builds every deck into ../static/slides/<slug>/index.html, which Hugo then
// copies verbatim into public/ — so a deck lands at https://shiv.me/slides/<slug>/.
//
//   node build.mjs                # everything
//   node build.mjs --only marp    # just the Marp decks
//   node build.mjs --only slidev  # just the Slidev decks
//
// Marp decks are single markdown files in marp/decks/.
// Slidev decks are self-contained npm projects in slidev/<slug>/.

import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, readdirSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const root = dirname(fileURLToPath(import.meta.url));
const outRoot = resolve(root, "..", "static", "slides");

const onlyIdx = process.argv.indexOf("--only");
const only = onlyIdx === -1 ? null : process.argv[onlyIdx + 1];

const run = (cmd, args, cwd) =>
  execFileSync(cmd, args, { cwd, stdio: "inherit", shell: process.platform === "win32" });

function buildMarp() {
  const deckDir = join(root, "marp", "decks");
  if (!existsSync(deckDir)) return [];

  const decks = readdirSync(deckDir).filter((f) => f.endsWith(".md"));
  for (const deck of decks) {
    const slug = deck.replace(/\.md$/, "");
    const out = join(outRoot, slug, "index.html");
    mkdirSync(dirname(out), { recursive: true });
    console.log(`\n[marp] ${slug}`);
    run("npx", [
      "--no-install",
      "marp",
      join(deckDir, deck),
      "--output", out,
      "--html",
      "--theme-set", join(root, "marp", "themes"),
      "--allow-local-files",
    ], root);
  }
  return decks.map((d) => d.replace(/\.md$/, ""));
}

function buildSlidev() {
  const deckRoot = join(root, "slidev");
  if (!existsSync(deckRoot)) return [];

  const decks = readdirSync(deckRoot, { withFileTypes: true })
    .filter((e) => e.isDirectory() && existsSync(join(deckRoot, e.name, "package.json")))
    .map((e) => e.name);

  for (const slug of decks) {
    const cwd = join(deckRoot, slug);
    console.log(`\n[slidev] ${slug}`);
    // Each deck carries its own dependency tree; install only when missing so
    // repeat local builds stay fast.
    if (!existsSync(join(cwd, "node_modules"))) {
      run("npm", [existsSync(join(cwd, "package-lock.json")) ? "ci" : "install"], cwd);
    }
    // --base must match the final URL or the asset paths break once deployed.
    run("npx", [
      "--no-install",
      "slidev", "build",
      "--base", `/slides/${slug}/`,
      "--out", join(outRoot, slug),
    ], cwd);
  }
  return decks;
}

mkdirSync(outRoot, { recursive: true });

const built = [
  ...(only === "slidev" ? [] : buildMarp()),
  ...(only === "marp" ? [] : buildSlidev()),
];

if (built.length === 0) {
  console.log("No decks found — nothing to build.");
} else {
  console.log(`\nBuilt ${built.length} deck(s) into static/slides/:`);
  for (const slug of built.sort()) console.log(`  /slides/${slug}/`);
}
