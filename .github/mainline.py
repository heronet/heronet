"""Update only the mainline section. Pass a Linux git checkout as argv[1]."""
from pathlib import Path
import subprocess
import sys
from lore_reviews import lore_rows

name = "Siratul Islam"
repo = "https://github.com/torvalds/linux"
# Author and message filters intersect in git log, so query them separately.
def history(filter_arg):
    return subprocess.check_output(["git", "-C", sys.argv[1], "log", "-i", filter_arg,
        "--format=%H%x09%an%x09%(trailers:key=Reviewed-by,valueonly,separator=%x09)"],
                                   errors="replace", text=True).splitlines()

authored = [line.split("\t")[0] for line in history("--author=" + name)
            if line.split("\t")[1].casefold() == name.casefold()]
reviews = []
for line in history("--grep=" + name):
    sha, author, *tags = line.split("\t")
    if any(tag.split("<")[0].strip().casefold() == name.casefold() for tag in tags):
        reviews.append(sha)
if not authored and not reviews:
    raise SystemExit("No matches. Check the repository and author name.")

def latest(commits):
    return f"[`{commits[0][:12]}`]({repo}/commit/{commits[0]})" if commits else "—"

block = f"""### Linux contributions

| Activity | Count | Latest activity |
| --- | ---: | --- |
| [Mainline commits authored]({repo}/commits/master/?author=heronet) | **{len(authored)}** | {latest(authored)} |
| Mainline commits with my Reviewed-by | **{len(reviews)}** | {latest(reviews)} |
{lore_rows()}

<sub>Series reviews cover all patches in that revision. Threads include reviews and discussions. Mainline credits are counted separately in torvalds/linux.</sub>"""
path = Path("README.md")
old = path.read_text()
start, end = "<!-- mainline:start -->", "<!-- mainline:end -->"
if old.count(start) != 1 or old.count(end) != 1 or old.index(start) >= old.index(end):
    raise SystemExit("Check README markers")
path.write_text(old.split(start)[0] + start + "\n" + block + "\n" + end + old.split(end)[1])
