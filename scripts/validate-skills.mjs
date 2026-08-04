import fs from "node:fs";
import path from "node:path";

const root = path.resolve(new URL("..", import.meta.url).pathname);
const requiredSections = [
  "## Use this skill when",
  "## Required input",
  "## Analysis workflow",
  "## Decision rules",
  "## Output format",
  "### Missing data",
  "### Approval gates",
  "## Guardrails",
];

// Output-standard enums: a section heading can exist while tables ignore the
// labels, so assert at least one enum string appears (the false-pass the
// section check alone would allow).
const requiredStrings = [
  "do_now / test / investigate / monitor / ignore / approval_needed",
  "export / screenshot / url / notes / hypothesis / needs_data",
];

function walk(dir) {
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  const files = [];
  for (const entry of entries) {
    const fullPath = path.join(dir, entry.name);
    if (entry.name === ".git") continue;
    if (entry.isDirectory()) files.push(...walk(fullPath));
    if (entry.isFile() && entry.name === "SKILL.md") files.push(fullPath);
  }
  return files;
}

const skillFiles = walk(root);
const failures = [];

for (const file of skillFiles) {
  const rel = path.relative(root, file);
  const text = fs.readFileSync(file, "utf8");

  if (!text.startsWith("---\n")) failures.push(`${rel}: missing opening frontmatter`);
  if (!/^name:\s*[a-z0-9-]+$/m.test(text)) failures.push(`${rel}: missing kebab-case name`);
  if (!/^description:\s+.{40,}$/m.test(text)) failures.push(`${rel}: missing useful description`);

  const frontmatterEnd = text.indexOf("\n---", 4);
  if (frontmatterEnd === -1) failures.push(`${rel}: missing closing frontmatter`);

  for (const section of requiredSections) {
    if (!text.includes(section)) failures.push(`${rel}: missing ${section}`);
  }

  for (const s of requiredStrings) {
    if (!text.includes(s)) failures.push(`${rel}: missing output-standard enum line`);
  }

  // Every ../ path a skill cites must exist relative to its folder.
  const refMatches = text.match(/\.\.\/[A-Za-z0-9_./-]+/g) || [];
  for (const ref of refMatches) {
    const target = path.resolve(path.dirname(file), ref.replace(/[).,`'":;]+$/, ""));
    if (!fs.existsSync(target)) failures.push(`${rel}: broken relative reference ${ref}`);
  }

  if (text.includes("—") || text.includes("–")) failures.push(`${rel}: contains dash character outside ASCII hyphen`);
}

if (skillFiles.length !== 20) {
  failures.push(`expected 20 skills, found ${skillFiles.length}`);
}

if (failures.length) {
  console.error(failures.join("\n"));
  process.exit(1);
}

console.log(`OK: ${skillFiles.length} skills validated`);
