# Job Postings API: open jobs from company career sites

Search open jobs straight from the career sites of companies that hire through **Workday, Greenhouse, Lever, Ashby, BambooHR, Workable, Paylocity, Oracle Recruiting Cloud, Recruitee, Personio, Teamtailor, Breezy HR and Rippling**, with one HTTP call. Every job comes back in the same shape: title, company, locations, remote flag, department, employment type, salary range (when the employer publishes one), posting date and the direct apply link.

The API runs on Apify: **[Job Postings API on Apify](https://apify.com/mockingbird_siren/company-jobs-greenhouse-lever-ashby)** (current job counts, coverage by system and full documentation are there). This repo has copy-and-run examples.

- **Price:** $1 per 1,000 jobs returned, plus Apify's standard $0.00005 per run start. Apify's free plan includes monthly credit to try it.
- **Freshness:** the index is rebuilt twice a day; jobs from companies you name are fetched live.
- **No login, no proxies, no LinkedIn:** the data is each company's own public careers-site data.

## Quick start

1. Create a free Apify account and copy your API token from [Settings > API & Integrations](https://console.apify.com/settings/integrations).
2. Run one of the examples:

```sh
export APIFY_TOKEN=your_token
python3 examples/search_jobs.py inputs/remote-data-engineers.json > jobs.json   # Python 3, standard library only
node examples/search_jobs.mjs inputs/remote-data-engineers.json > jobs.json     # Node 18+
sh examples/search_jobs.sh inputs/remote-data-engineers.json > jobs.json        # curl
```

Each call starts a run and returns the jobs as a JSON array when it finishes (the `run-sync-get-dataset-items` endpoint).

## Ready-made inputs

| File | What it finds |
|---|---|
| [`inputs/remote-data-engineers.json`](inputs/remote-data-engineers.json) | Remote data and analytics engineers posted in the last 7 days |
| [`inputs/named-companies.json`](inputs/named-companies.json) | Every open job at the companies you name, fetched live |
| [`inputs/new-jobs-today.json`](inputs/new-jobs-today.json) | US sales roles posted or first seen in the last day (run it daily for a new-jobs feed) |
| [`inputs/salary-published-germany.json`](inputs/salary-published-germany.json) | Software jobs in Germany that publish a salary |
| [`inputs/senior-remote-software-no-agencies.json`](inputs/senior-remote-software-no-agencies.json) | Senior and lead remote software and data jobs from the last week, staffing agencies left out |

## Input fields

| Field | What it does |
|---|---|
| `keywords` | Titles containing any of these words or phrases (whole words; end with `*` for "starts with"). |
| `excludeKeywords` | Drop titles containing any of these, e.g. `senior`, `intern`. |
| `locations` / `excludeLocations` | Location text to keep or drop. `United States`, `USA`, `Canada` and `UK` also match jobs listed only by state, province or city. |
| `remoteOnly` | Only jobs the employer marks remote, or with a remote location. |
| `postedWithinDays` | Only jobs posted (or first seen) in the last N days. |
| `departments` | e.g. `Engineering`, `Data`. |
| `ats` | Only these systems, e.g. `["greenhouse", "lever"]`. |
| `hasSalary` | Only jobs that publish a salary range. |
| `seniority` | `Intern`, `Entry`, `Mid`, `Senior`, `Lead`, `Manager`, `Director`, `Executive`, from title words. Titles without a level word are left out. |
| `jobCategories` | Any of 33 categories (`Software`, `Healthcare`, `Sales`, `Data & Analytics`...; full list on the [listing](https://apify.com/mockingbird_siren/company-jobs-greenhouse-lever-ashby#labels-seniority-category-employment-type-work-arrangement-agencies)). |
| `employmentTypes` | `FULL_TIME`, `PART_TIME`, `CONTRACTOR`, `TEMPORARY`, `INTERN`, `VOLUNTEER`, `PER_DIEM`. |
| `workArrangement` | `Remote`, `Hybrid`, `On-site`. |
| `excludeAgencies` | Drop jobs posted by staffing agencies, recruiting firms and job-repost platforms. |
| `companies` | Careers URLs or company names; these are fetched live. |
| `includeDescription` | Add the plain-text job description (slower). |
| `maxResults` | Cap on jobs returned, newest first. You pay per job. |

## Output

```json
{
  "ats": "ashby",
  "company": "Ramp",
  "title": "Software Engineer, Security, Cloud",
  "location": "New York, NY (HQ)",
  "locations": ["New York, NY (HQ)", "Remote (Canada)", "Remote (US)", "Miami, FL"],
  "remote": true,
  "department": "Engineering",
  "employmentType": "FullTime",
  "postedAt": "2026-04-07T17:12:35Z",
  "url": "https://jobs.ashbyhq.com/ramp/34413f8d-26bf-4bbc-8ade-eb309a0e2245",
  "salaryMin": 211400,
  "salaryMax": 290600,
  "salaryCurrency": "USD",
  "salaryInterval": "YEAR",
  "seniority": "",
  "jobCategories": ["Software"],
  "employmentTypes": ["FULL_TIME"],
  "workArrangement": "Hybrid",
  "isAgency": false
}
```

The last five fields are labels set by fixed rules from the title, department, the system's own fields and the company name; empty when the job doesn't say. How each is set: [Labels](https://apify.com/mockingbird_siren/company-jobs-greenhouse-lever-ashby#labels-seniority-category-employment-type-work-arrangement-agencies).

## Guides

- [How to get job postings straight from company career sites with Python](https://jewellmine.com/guides/job-postings-api-python): reading Greenhouse and Lever feeds yourself, why Workday is harder, and searching all 13 systems at once.
- [Find companies hiring for a role](https://jewellmine.com/guides/companies-hiring-for-a-role): one row per company, with open roles, new roles in the last 7 and 30 days, locations and seniority.

## Use it from Claude, Cursor or another AI assistant

Free, with no sign-in: [public-data-mcp](https://github.com/wjewell3/public-data-mcp) at `https://jewellmine.com/mcp` answers weekly who-is-hiring questions by job category. For the full data, use the address below.

Add this address as an MCP server. It loads only the job postings, companies hiring and remote jobs searches, and the first time you use it, it asks you to sign in to Apify (runs are billed to your Apify account):

```
https://mcp.apify.com?tools=mockingbird_siren/company-jobs-greenhouse-lever-ashby,mockingbird_siren/companies-hiring-signals,mockingbird_siren/remote-jobs-search
```

- **Claude:** open Customize > Connectors > Add custom connector, and paste the address.
- **Claude Code:** `claude mcp add --transport http job-postings "https://mcp.apify.com?tools=mockingbird_siren/company-jobs-greenhouse-lever-ashby,mockingbird_siren/companies-hiring-signals,mockingbird_siren/remote-jobs-search"`
- **Cursor, VS Code and other MCP clients:** add it to your MCP settings as `{"mcpServers": {"job-postings": {"url": "https://mcp.apify.com?tools=mockingbird_siren/company-jobs-greenhouse-lever-ashby,mockingbird_siren/companies-hiring-signals,mockingbird_siren/remote-jobs-search"}}}`

Then ask in plain words, for example: "Find senior data engineer jobs posted in the last 7 days in Texas, leaving out staffing agencies."

## Issues

Questions, missing companies or wrong data: open an issue here or on the Apify listing's **Issues** tab.

## License

The examples in this repo are MIT licensed. The job data belongs to the employers who publish it.
