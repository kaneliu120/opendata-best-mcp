# OpenData Best — Terms of Service (draft for the AI channel)

> **Status of this document**: DRAFT prepared 2026-11-28 for marketplace submissions.
> The canonical published version lives at
> [shop.opendata.best/pages/terms](https://shop.opendata.best/pages/terms) with the
> acceptable-use policy at
> [shop.opendata.best/pages/acceptable-use](https://shop.opendata.best/pages/acceptable-use).
>
> **Gap analysis** — sections marked `[NEW — needs publishing]` are required for the AI
> channel (wallet billing, per-row pricing, trial credit) and do not yet exist in the
> shop's published terms, which currently describe fixed-price collection *orders*.
> They must be added before marketplace reviewers compare the terms URL with the service.

## How records are counted

Before export, we remove empty and failed records and deduplicate by source ID or source
URL; without either, only identical rows are removed. Records can repeat across separate
tasks. A delivered record still counts if optional public fields are blank. Essential fields
and special filters must be agreed before payment; contact us for a custom request.

`[NEW — needs publishing]` On the AI channel (`ai.opendata.best`), one row is one entity —
one product, one listing, one job posting, one review — never a whole inventory packed into
a single row.

## Per-row pricing and wallet billing

`[NEW — needs publishing]`

- AI channel usage is billed **per delivered row** from your prepaid account wallet. The
  default unit price is **0.005 USD per row**; each data source shows its exact price and
  per-call row cap through the free discovery tools before you run anything.
- When a collection starts, the estimated amount (rows × unit price) is **reserved** on your
  wallet. The capture is a cumulative high-water mark of rows actually delivered, and the
  unused part of the hold is released when the job finishes.
- **Zero-row results, collection failures and timeouts are never charged.** Re-reading rows
  already delivered to you is free.
- If your balance cannot cover the reservation, the job is not started.
- Safety limits: at most 3 concurrent jobs and at most 2,000 delivered+reserved rows per
  rolling 24 hours per account across all sources (contact support to raise them).

## Top-ups, trial credit and refunds

`[NEW — needs publishing]`

- The wallet can be topped up with PayPal, USDT, USDC (Base) or Wise.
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
Historical shop orders: most orders arrive within 24–48 hours of payment, and delivery is
guaranteed within 72 hours of payment.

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
