#!/bin/sh
# Search open jobs from company career sites through the Job Postings API on Apify.
#   export APIFY_TOKEN=...      (https://console.apify.com/settings/integrations)
#   sh examples/search_jobs.sh inputs/remote-data-engineers.json > jobs.json
# You pay per job returned (see the README), so keep maxResults small while testing.
set -eu
: "${APIFY_TOKEN:?Set APIFY_TOKEN first.}"
curl -sS --fail-with-body -X POST \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  --data @"${1:-inputs/remote-data-engineers.json}" \
  "https://api.apify.com/v2/acts/mockingbird_siren~company-jobs-greenhouse-lever-ashby/run-sync-get-dataset-items"
