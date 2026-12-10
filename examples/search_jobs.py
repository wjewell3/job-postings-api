"""Search open jobs from company career sites through the Job Postings API on Apify.

Usage:
    export APIFY_TOKEN=...            # https://console.apify.com/settings/integrations
    python3 examples/search_jobs.py inputs/remote-data-engineers.json > jobs.json

Standard library only. You pay per job returned (see the README), so keep maxResults small while testing.
"""
import json
import os
import sys
import urllib.error
import urllib.request

ACTOR = "mockingbird_siren~company-jobs-greenhouse-lever-ashby"
URL = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"


def search(inp, token):
    req = urllib.request.Request(URL, data=json.dumps(inp).encode(), method="POST",
                                 headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:        # e.g. 400 when an input field is invalid: Apify says which
        sys.exit(f"HTTP {e.code}: {e.read().decode(errors='replace')[:1000]}")


if __name__ == "__main__":
    token = os.environ.get("APIFY_TOKEN") or sys.exit("Set APIFY_TOKEN first.")
    inp = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {"keywords": ["data engineer"], "remoteOnly": True, "maxResults": 10}
    jobs = search(inp, token)
    json.dump(jobs, sys.stdout, indent=1, ensure_ascii=False)
    print(f"\n{len(jobs)} jobs", file=sys.stderr)
    for j in jobs[:10]:
        print(f"  {j.get('company', '')[:28]:28s} {j.get('title', '')[:60]:60s} {j.get('location', '')[:30]}", file=sys.stderr)
