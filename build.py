#!/usr/bin/env python3
"""deals.tsv -> README.md. Expired deals drop out by date.
`--check` also re-reads every seller page and leaves out a deal whose quoted offer is gone. Standard library only."""
import csv, datetime, html, pathlib, re, sys, time, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
TODAY = datetime.datetime.now(datetime.timezone.utc).date()
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15"


def rows():
    with open(ROOT / "deals.tsv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def live(r):
    return r["ends"] == "none" or datetime.date.fromisoformat(r["ends"]) >= TODAY


def norm(s):
    s = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)\b.*?</\1>", " ", s, flags=re.S | re.I)))
    return re.sub(r"[\W_]+", "", s).lower()


def check(r):
    """'ok', 'gone' (page read, offer not on it) or 'unread' (page could not be read)."""
    try:
        req = urllib.request.Request(r["evidence_url"], headers={"User-Agent": UA, "Accept-Language": "en"})
        with urllib.request.urlopen(req, timeout=25) as res:
            page = res.read(6_000_000).decode("utf-8", "replace")
    except Exception as e:
        return f"unread ({type(e).__name__})"
    q = norm(r["evidence_quote"])
    return "ok" if q and (q in norm(page) or q in re.sub(r"[\W_]+", "", html.unescape(page)).lower()) else "gone"


def cell(s):
    return s.replace("|", "\\|").strip()


def render(rs, date):
    rs = sorted((r for r in rs if live(r)), key=lambda r: (r["category"].lower(), r["name"].lower()))
    out, cat = [], None
    for r in rs:
        if r["category"] != cat:
            cat = r["category"]
            out += ["", f"### {cat}", "", "| App | What it does | Deal | Price | Code | Ends |", "|---|---|---|---|---|---|"]
        price = f"~~{r['price_regular']}~~ {r['price_deal']}" if r["price_regular"] != "-" else r["price_deal"]
        price = "see page" if price == "-" else price
        code = f"`{r['code']}`" if r["code"] not in ("", "-", "none") else "-"
        ends = "not stated" if r["ends"] == "none" else datetime.date.fromisoformat(r["ends"]).strftime("%b %-d, %Y")
        out.append(f"| [{cell(r['name'])}]({r['url']}) | {cell(r['what'])} | {cell(r['discount'])} | {cell(price)} | {code} | {ends} |")
    body = (ROOT / "template.md").read_text(encoding="utf-8")
    return body.replace("{{COUNT}}", str(len(rs))).replace("{{DATE}}", date).replace("{{DEALS}}", "\n".join(out).strip())


def main():
    rs = [r for r in rows() if live(r)]
    date = max(r["checked_at"][:10] for r in rs)
    if "--check" in sys.argv:
        keep = []
        for r in rs:
            s = check(r)
            print(f"{s:24} {r['name']}  {r['evidence_url']}")
            if s != "gone":
                keep.append(r)
            time.sleep(1)
        if len(keep) < len(rs) / 2:
            print("more than half gone at once: not trusting this run")
            return 1
        rs, date = keep, TODAY.isoformat()
    (ROOT / "README.md").write_text(render(rs, date), encoding="utf-8")
    print(f"README.md: {len(rs)} deals")
    return 0


if __name__ == "__main__":
    sys.exit(main())
