// Deterministic release-note validator. Exposed as the MCP tool validate_release_note.
// Source of truth: plugins/release-notes/skills/release-notes-checklist/SKILL.md. The checks here mirror it; change both together.
import { readFileSync } from "fs";

type Check = { check: string; pass: boolean; found?: string[] };

export function validateReleaseNote(draftPath: string, termsPath: string, hasBreaking: boolean) {
  const text = readFileSync(draftPath, "utf8");
  const banned = readFileSync(termsPath, "utf8")
    .split("\n").slice(1).map(l => l.split(",")[0]?.trim()).filter(Boolean);

  const found = (re: RegExp) => Array.from(new Set(text.match(re) ?? []));
  const bannedFound = banned.filter(t => new RegExp(`\\b${t}\\b`, "i").test(text));

  const checks: Check[] = [
    { check: "version_present", pass: /\b\d+\.\d+\b/.test(text.split("\n")[0] ?? "") },
    { check: "date_present", pass: /\d{4}-\d{2}-\d{2}/.test(text.split("\n")[0] ?? "") },
    { check: "breaking_change_flagged", pass: !hasBreaking || /Breaking Changes/.test(text) },
    { check: "no_banned_terms", pass: bannedFound.length === 0, found: bannedFound },
    { check: "no_ticket_ids", pass: found(/\b[A-Z]{2,6}-\d{2,6}\b/g).length === 0, found: found(/\b[A-Z]{2,6}-\d{2,6}\b/g) },
    { check: "no_internal_urls", pass: !/https?:\/\/\S*(internal|corp|intranet)\S*/i.test(text) },
    { check: "no_placeholders", pass: !/\b(TODO|TBD|XXX)\b/.test(text) },
    { check: "has_sections", pass: /^## /m.test(text) },
  ];

  const passed = checks.filter(c => c.pass).length;
  return { score: Math.round((100 * passed) / checks.length), checks };
}
