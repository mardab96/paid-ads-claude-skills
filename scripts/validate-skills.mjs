import fs from "node:fs";
import path from "node:path";

const root = path.resolve(new URL("..", import.meta.url).pathname);
const requiredSections = [
  "## Use this skill when",
  "## Required input",
  "## Analysis workflow",
  "## Output format",
  "## Guardrails",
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
