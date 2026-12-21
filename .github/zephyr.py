"""Update Zephyr totals from public GitHub activity. Run from the profile root."""
import json
from pathlib import Path
import subprocess
from urllib.parse import urlencode

REPO = "zephyrproject-rtos/zephyr"
BASE = "https://github.com/" + REPO
START, END = "<!-- zephyr:start -->", "<!-- zephyr:end -->"


def api(path):
    return json.loads(subprocess.check_output(["gh", "api", path]))


def search(kind, terms, page=1):
    query = urlencode({"q": f"repo:{REPO} {terms}", "per_page": 100, "page": page})
    data = api(f"search/{kind}?{query}")
    if data["incomplete_results"] or not data["items"]:
        raise ValueError("Incomplete or empty GitHub search. Keeping existing numbers.")
    return data


def reviewed_prs():
    terms = "is:pr reviewed-by:heronet -author:heronet"
    first = search("issues", terms)
    count = first["total_count"]
    if count > 1000:
        raise ValueError("Split review search by date before publishing over 1000 PRs.")
    numbers = {p["number"] for p in first["items"]}
    for page in range(2, (count + 99) // 100 + 1):
        numbers.update(p["number"] for p in search("issues", terms, page)["items"])
    if len(numbers) != count:
        raise ValueError("Review search changed during pagination. Retry.")
    return sorted(numbers)


def decisions(numbers):
    # Match sirat.me: keep one review per (PR, state), including both states
    # when a change request was followed by approval.
    result = {}
    for number in numbers:
        page = 1
        while True:
            rows = api(f"repos/{REPO}/pulls/{number}/reviews?per_page=100&page={page}")
            for r in rows:
                if (r.get("user") or {}).get("login") != "heronet" or not r.get("submitted_at"):
                    continue
                if r["state"] in ("APPROVED", "CHANGES_REQUESTED"):
                    key = (number, r["state"])
                    result[key] = max(result.get(key, ("", 0)), (r["submitted_at"], r["id"]))
            if len(rows) < 100:
                break
            page += 1
    return result


def render():
    commits = search("commits", "author:heronet")["total_count"]
    merged = search("issues", "is:pr author:heronet is:merged")["total_count"]
    reviews = decisions(reviewed_prs())
    if not reviews:
        raise ValueError("No review decisions found.")
    unique = len({n for n, _ in reviews})
    return f"""| Zephyr activity | Count |
| --- | ---: |
| [Commits authored on main]({BASE}/commits/main/?author=heronet) | **{commits}** |
| [Merged pull requests]({BASE}/pulls?q=is%3Apr+author%3Aheronet+is%3Amerged) | **{merged}** |
| [PRs with a review decision](https://www.sirat.me/#zephyr-reviews) | **{unique}** |"""


def update():
    path = Path("README.md")
    old = path.read_text()
    if old.count(START) != 1 or old.count(END) != 1 or old.index(START) >= old.index(END):
        raise ValueError("Check Zephyr markers in README.md")
    block = render()
    print(block)
    path.write_text(old.split(START)[0] + START + "\n" + block + "\n" + END + old.split(END)[1])


if __name__ == "__main__":
    update()
