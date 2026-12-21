"""Mirror heronet/website src/lib/server/lore.ts at a031ffc4, using the full mailbox."""
from collections import defaultdict
from email import policy, message_from_bytes
from email.utils import parseaddr, parsedate_to_datetime
import gzip
import re
import subprocess
from urllib.parse import quote, urlencode

ADDRESSES = ("siratul.islam@linux.dev", "email@sirat.me")
BASE = "https://lore.kernel.org/all/"
QUERY = " OR ".join("f:" + a for a in ADDRESSES)
TAG = re.compile(r'^Reviewed-by:[ \t]+Siratul Islam[ \t]+<([^>\s]+)>[ \t]*\r?$', re.I | re.M)
PATCH = re.compile(r'^\[([^\]]*\bPATCH\b[^\]]*)\]', re.I)


def position(subject):
    match = PATCH.match(re.sub(r'^(?:Re:\s*)+', '', subject, flags=re.I))
    if not match:
        return None
    flags = match[1]
    pair = re.search(r'\b(\d+)/(\d+)\b', flags)
    version = re.search(r'\bv(\d+)\b', flags, re.I)
    index, total = map(int, pair.groups()) if pair else (1, 1)
    if 0 < total < 2**53 and index <= total:
        return int(version[1]) if version else 1, index, total


def first_id(header):
    match = re.search(r'<([^<>\s]+)>', str(header))
    return match[1] if match else None


def threads(data):
    if not data.startswith(b"From mboxrd@z "):
        raise ValueError("Expected a lore mboxrd archive")
    messages = {}
    for raw in re.split(br"(?m)^From mboxrd@z .*\n", data)[1:]:
        msg = message_from_bytes(raw, policy=policy.default)
        if parseaddr(str(msg.get("From", "")))[1].lower() not in ADDRESSES:
            continue
        subject = str(msg.get("Subject", "")).strip()
        mid = first_id(msg["Message-ID"])
        if not mid or not subject or re.match(r'^\[[^\]]*\bPATCH\b', subject, re.I):
            continue
        try:
            date = parsedate_to_datetime(str(msg["Date"])).timestamp()
        except (ValueError, OverflowError):
            continue
        root = first_id(msg["References"]) or first_id(msg["In-Reply-To"]) or mid
        part = msg.get_body(preferencelist=("plain",))
        body = part.get_content(errors="replace") if part else ""
        tagged = any(address.lower() in ADDRESSES for address in TAG.findall(body))
        messages.setdefault(mid, (date, root, mid, tagged, position(subject)))

    groups = defaultdict(list)
    for item in sorted(messages.values(), key=lambda x: x[0], reverse=True):
        groups[item[1]].append(item)
    for replies in groups.values():
        reviews = [reply for reply in replies if reply[3]]
        versions = {}
        for *_, patch in reviews:
            if patch:
                version, index, total = patch
                versions.setdefault(version, (total, set()))[1].add(index)
        # A tagged 0/N covers all N patches in that revision, including individual tags.
        covered = sum(n if 0 in ids else len(ids) for n, ids in versions.values())
        yield (reviews or replies)[0][2], bool(reviews), covered


def lore_rows():
    url = BASE + "?" + urlencode({"q": QUERY, "x": "m"})
    archive = subprocess.check_output([
        "curl", "--fail", "--silent", "--show-error", "--retry", "3",
        "--max-time", "120", "-X", "POST", url])
    entries = list(threads(gzip.decompress(archive)))
    reviews = [entry for entry in entries if entry[1]]
    coverage = sum(entry[2] for entry in reviews)
    if not coverage:
        raise ValueError("No patch coverage found. Keeping the previous README.")
    print(f"{coverage} patches, {len(reviews)} review threads, {len(entries)} total threads")
    def row(label, count, items):
        link = BASE + quote(items[0][0], safe='') + "/"
        return f"| [{label}](https://www.sirat.me/#reviews) | **{count}** | [Thread]({link}) |"
    return row("Patches reviewed", coverage, reviews) + "\n" + row(
        "Mailing-list threads participated in", len(entries), entries)
