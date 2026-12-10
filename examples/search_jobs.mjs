// Search open jobs from company career sites through the Job Postings API on Apify. Node 18+ (built-in fetch).
//   export APIFY_TOKEN=...      (https://console.apify.com/settings/integrations)
//   node examples/search_jobs.mjs inputs/remote-data-engineers.json > jobs.json
// You pay per job returned (see the README), so keep maxResults small while testing.
import { readFileSync } from "node:fs";

const ACTOR = "mockingbird_siren~company-jobs-greenhouse-lever-ashby";
const token = process.env.APIFY_TOKEN;
if (!token) { console.error("Set APIFY_TOKEN first."); process.exit(1); }
const input = process.argv[2] ? JSON.parse(readFileSync(process.argv[2], "utf8"))
                              : { keywords: ["data engineer"], remoteOnly: true, maxResults: 10 };
const res = await fetch(`https://api.apify.com/v2/acts/${ACTOR}/run-sync-get-dataset-items`, {
  method: "POST",
  headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" },
  body: JSON.stringify(input),
});
if (!res.ok) { console.error(`HTTP ${res.status}: ${await res.text()}`); process.exit(1); }
const jobs = await res.json();
console.log(JSON.stringify(jobs, null, 1));
console.error(`${jobs.length} jobs`);
