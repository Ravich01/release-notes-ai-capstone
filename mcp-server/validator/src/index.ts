#!/usr/bin/env node
// MCP server: the release-note validator and the terminology check.
// Tools: validate_release_note, terminology_check. Built with: npm run build.
import { readFileSync } from "fs";
import { dirname, resolve } from "path";
import { fileURLToPath } from "url";
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { validateReleaseNote } from "./validate.js";

const server = new McpServer({ name: "release-notes-validator", version: "1.0.0" });

function reply(value: unknown, isError = false) {
  return {
    content: [{ type: "text" as const, text: JSON.stringify(value, null, 2) }],
    isError,
  };
}

function termPairs(termsPath: string): { banned: string; approved: string }[] {
  return readFileSync(termsPath, "utf8")
    .split("\n")
    .slice(1)
    .map(line => line.split(","))
    .filter(cols => cols.length >= 2 && cols[0].trim() !== "")
    .map(cols => ({ banned: cols[0].trim(), approved: cols[1].trim() }));
}

server.tool(
  "validate_release_note",
  "Check a release-note draft against the deterministic checklist (version, date, breaking-change flag, banned terms, ticket IDs, internal URLs, placeholders, sections). Returns a score out of 100 and each check.",
  {
    draftPath: z.string().describe("Path to the release-note draft (Markdown)."),
    termsPath: z.string().describe("Path to the terminology CSV (header row, then banned,approved pairs)."),
    hasBreaking: z.boolean().describe("True if the draft has breaking changes, so it must flag them."),
  },
  async ({ draftPath, termsPath, hasBreaking }) => {
    try {
      return reply(validateReleaseNote(draftPath, termsPath, hasBreaking));
    } catch (error) {
      return reply({ error: String(error) }, true);
    }
  },
);

server.tool(
  "terminology_check",
  "Find banned terms in a draft and suggest the approved replacement for each, from the terminology CSV.",
  {
    draftPath: z.string().describe("Path to the draft (Markdown)."),
    termsPath: z.string().describe("Path to the terminology CSV."),
  },
  async ({ draftPath, termsPath }) => {
    try {
      const text = readFileSync(draftPath, "utf8");
      const violations = termPairs(termsPath)
        .filter(({ banned }) => new RegExp(`\\b${banned.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}\\b`, "i").test(text))
        .map(({ banned, approved }) => ({ found: banned, use_instead: approved }));
      return reply({ file: draftPath, violations_found: violations.length, violations,
        status: violations.length === 0 ? "PASS" : "NEEDS_REVISION" });
    } catch (error) {
      return reply({ error: String(error) }, true);
    }
  },
);


// Read-only reference resources. Files are read from the repo root (three folders up from dist/).
const REPO_ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "../../..");
const RESOURCES: { name: string; uri: string; file: string; mime: string; description: string }[] = [
  { name: "terminology", uri: "release-notes://terminology", file: "plugins/release-notes/skills/terminology-guard/terms.csv", mime: "text/csv", description: "Banned terms and approved replacements" },
  { name: "spelling", uri: "release-notes://spelling", file: "plugins/release-notes/skills/release-notes-style/spelling.csv", mime: "text/csv", description: "Misspellings and corrections" },
  { name: "jira-rules", uri: "release-notes://jira-rules", file: "plugins/release-notes/rules/jira-rules.md", mime: "text/markdown", description: "The Jira rules (one copy)" },
  { name: "checklist", uri: "release-notes://checklist", file: "plugins/release-notes/skills/release-notes-checklist/SKILL.md", mime: "text/markdown", description: "The review checklist" },
];

for (const r of RESOURCES) {
  server.resource(r.name, r.uri, { description: r.description, mimeType: r.mime }, async (uri) => ({
    contents: [{ uri: uri.href, mimeType: r.mime, text: readFileSync(resolve(REPO_ROOT, r.file), "utf8") }],
  }));
}

const transport = new StdioServerTransport();
await server.connect(transport);
