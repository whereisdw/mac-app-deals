# Mac app deals: Christmas and New Year 2027

{{COUNT}} Mac apps on sale right now. Each offer was read on the seller's own page. Last check: {{DATE}}. Expired deals are removed automatically.

No affiliate links. Links go straight to the seller.

{{DEALS}}

Prices are the seller's own, and tax may be added at checkout. "Not stated" means the seller gives no end date, so the offer may end at any time.

## Add a deal

[Open an issue](../../issues/new?template=deal.yml) or send a pull request that adds one line to `deals.tsv`. Listing is free, for your own app or one you use.

A deal is listed when:

- the app runs on macOS
- the discount is on the seller's public page, with a number (a percentage or a price)
- the link has no affiliate or referral code

## How it stays correct

- `build.py` writes this page from `deals.tsv` and leaves out anything past its end date.
- Every day a job opens each seller page and looks for the quoted offer. If the offer is gone, the deal is removed. If a page can't be opened, the deal stays until its end date.
- Found a wrong price? [Open an issue](../../issues/new) with the link.

## Who makes this

I'm Dawon Lee, a solo Mac developer. My app is [Lidnight](https://lidnight.app/en/?from=sad-c-macdeal). It keeps a MacBook running with the lid closed while Claude Code or Codex works, then lets it sleep. It isn't on sale right now, so it isn't in the list. The link carries a tag that counts visits from this page and nothing else.
