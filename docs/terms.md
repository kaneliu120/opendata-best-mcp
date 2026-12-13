# OpenData Shop — Terms of Service (working copy for the AI channel)

> **Status of this document**: the canonical published version lives at
> [shop.opendata.best/pages/terms](https://shop.opendata.best/pages/terms) —
> **published 2026-11-28, including the AI-channel sections** (per-row pricing, OpenData
> balance billing, top-ups/trial credit/refunds, accounts and keys). This file is the working
> copy behind those sections; where wording differs, the published page prevails.
> The acceptable-use policy is at
> [shop.opendata.best/pages/acceptable-use](https://shop.opendata.best/pages/acceptable-use).

## How records are counted

Before export, we remove empty and failed records and deduplicate by source ID or source
URL; without either, only identical rows are removed. Records can repeat across separate
tasks. A delivered record still counts if optional public fields are blank. Essential fields
and special filters must be agreed before payment; contact us for a custom request.

`[NEW — needs publishing]` On the AI channel (`ai.opendata.best`), one row is one entity —
one product, one listing, one job posting, one review — never a whole inventory packed into
a single row.

## Per-row pricing and balance billing

`[NEW — needs publishing]`

- AI channel usage is billed **per delivered row** from your prepaid OpenData balance. The
  default unit price is **0.005 USD per row**; each data source shows its exact price and
  per-call row cap through the free discovery tools before you run anything.
- When a collection starts, the estimated amount (rows × unit price) is **reserved** on your
  OpenData balance. The capture is a cumulative high-water mark of rows actually delivered, and the
  unused part of the hold is released when the job finishes.
- **Zero-row results, collection failures and timeouts are never charged.** Re-reading rows
  already delivered to you is free.
- If your balance cannot cover the reservation, the job is not started.
- Safety limits: at most 3 concurrent jobs and at most 2,000 delivered+reserved rows per
  rolling 24 hours per account across all sources (contact support to raise them).

## Rows answered from recent results

Published 2026-12-13.

- If someone already collected the same request recently, we can answer from that stored
  result instead of collecting it again. These rows come from the same public pages. Each
  response says so: the `X-Cache` header is `HIT`, and the response shows `fetchedAt`, the
  time the rows were collected, and `ageSec`, their age in seconds.
- Stored results are used only within a maximum age for each kind of data. Odds and ticket
  availability are never answered from stored results. Prices and menus are used for up to
  6 hours, search results for up to 1 hour, listings, contacts and results for up to 24
  hours, and profiles and reviews for up to 7 days. You can ask for a shorter age with
  `maxAgeSec`, or for fresh collection only with `freshness: "live"`.
- When you pay us directly (x402, MPP, your balance or our own API), rows answered from
  stored results cost 30% of the live row price, and at least one twentieth of a US cent
  (0.0005 USD) per row. They are never more than the live price. On third-party
  marketplaces, such as RapidAPI, API.market and APIHub, they are billed at the normal row
  price. When you pay a fixed amount in advance (x402, MPP or a balance hold), the quote
  already says whether the stored or the live price applies. If the stored result is no
  longer available when your job runs, we collect it live and still charge only the quoted
  amount.
- Stored rows count toward the same daily row limit as live rows. Zero-row results remain
  free.

## Top-ups, trial credit and refunds

`[NEW — needs publishing]`

- Your OpenData balance can be topped up with PayPal, USDT, USDC (Base) or Wise.
- **New accounts receive a small trial credit (currently 1 USD) so the service can be
  evaluated. Trial credit is not refundable, not transferable and cannot be withdrawn; it is
  consumed before any topped-up balance.**
- Topped-up balance is consumed in the order it was added. Unused topped-up balance can be
  refunded to the original payment method on request, minus any payment-provider fees that
  are not returned to us; trial credit is always excluded from refunds.
- If fewer rows are delivered than you were charged for, the difference is credited back to
  your account balance automatically.

(Existing shop orders keep the fixed price confirmed at checkout; the per-row model above
applies to the AI channel only.)

## Delivery timing

Most interactive extraction jobs finish inside the synchronous wait window; larger jobs keep
running in the background and their rows stay retrievable for **24 hours** after completion.
Shop orders: delivery is guaranteed within 30 minutes of payment.

## Access and use

Standard packs use public pages only. Custom work on your own system or data you are entitled
to authorize requires written evidence of those rights and an assessment of the proposed
access method before a quote. A verbal assurance alone is insufficient. Technical complexity
does not establish permission.

We decline unauthorized access or bypass of logins, CAPTCHA or paywalls, and pause projects
where rights are unclear. No harassment, spam, doxxing, re-identification or resale of our
raw tables. Public availability does not itself establish lawful use or the source owner's
permission. Do not submit passwords or session cookies through the request form — **or
through any tool call on the AI channel** `[NEW — needs publishing, adapted]`.

`[NEW — needs publishing]` AI channel accounts are individual. Do not share or resell your
API keys; keys used through resold or shared accounts may be suspended. Rate and concurrency
limits protect the collection fleet; do not attempt to circumvent them by creating multiple
accounts.

Stored results are shared: a request you make can be answered from rows collected for
another customer, and rows collected for you can answer later requests from others. Your
identity, account and request history are never part of a stored result.

## Corrections and refunds

After delivery matching your confirmed requirements, a change of mind or an error in details
you supplied does not by itself entitle you to a refund. If a file is inaccessible or damaged,
we used the wrong city or scope, or an agreed essential field is missing, we will investigate
and provide a replacement, rerun or appropriate partial or full refund. Changes to correctly
fulfilled requirements may need a new quote. This policy does not limit rights under
applicable law or payment-provider rules.

`[NEW — needs publishing]` On the AI channel, because only actually delivered rows are ever
captured, billing disputes reduce to whether rows were delivered and charged correctly —
contact support with the job ID and we will audit the capture ledger.

## Acceptable use

The full acceptable-use policy is at
[shop.opendata.best/pages/acceptable-use](https://shop.opendata.best/pages/acceptable-use)
and applies to the AI channel unchanged.

## Contact

**kane@opendata.best** — include your account email and, for billing questions, the job ID.
