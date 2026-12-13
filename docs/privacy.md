# OpenData Shop — Privacy Policy (working copy for the AI channel)

> **Status of this document**: the canonical published version lives at
> [shop.opendata.best/pages/privacy](https://shop.opendata.best/pages/privacy) —
> **published 2026-11-28, including the AI-channel sections** (English in all locales;
> full translations follow the shop's translation pipeline). This file is the working
> copy behind those sections; where wording differs, the published page prevails.

Service name: OpenData Shop MCP / AI data channel (`ai.opendata.best`).
Store name: OpenData Shop. Service and privacy enquiries: **kane@opendata.best**.

## Information we collect

We collect contact and checkout email, order and payment references, your collection
requirements, and device/IP information used for security. Payment providers process
payment credentials; we do not store full card numbers.

`[NEW — needs publishing]` For the AI channel specifically we also store:

- **API key hashes.** Your `odk_...` keys are stored as hashes; the plaintext key is shown
  once at creation. Logs carry only a short hash of the key or account, never the key itself.
- **Balance and usage records.** Balance, top-up references (PayPal / USDT / USDC-Base / Wise
  transaction references), rows delivered per job, and per-job reservation/capture amounts.
- **Job parameters.** The extraction parameters your agent sends (site, endpoint, query
  arguments) and the resulting rows for 24 hours so they can be delivered to you; job records
  are needed for billing audit and dispute handling.
- **OAuth tokens** `[once OAuth 2.1 ships]`: authorization codes, refresh tokens and their
  scopes, needed to operate the sign-in flow.

## Third-party sign-in

If you choose Google, Microsoft or GitHub sign-in, Clerk and the selected provider process
your basic profile, email address, account identifiers and sign-in session information to
authenticate and protect your account. This sign-in does not request access to your inbox,
files or repositories. You can unlink third-party sign-in from your account; unlinking does
not delete your orders or task records. For access or deletion requests, contact
kane@opendata.best.

## What your AI assistant sends us

`[NEW — needs publishing]` When you connect an AI assistant (Claude, Gemini CLI, ChatGPT, VS Code
or another MCP client) to `ai.opendata.best`:

- The assistant sends tool calls on your behalf, containing the parameters you asked for
  (for example a city, a keyword, a URL).
- We do **not** receive your conversation with the assistant, your prompts as a whole, or
  any files the assistant can access — only the specific tool-call arguments.
- We do not use your job parameters or results to train models, and we do not sell your
  briefs or usage patterns for advertising.

## Stored results shared across customers

Published 2026-12-13.

To answer repeated requests quickly and, when you pay us directly, at a lower price, we keep
the rows collected from public pages, together with the request parameters that produced
them and the time they were collected. These stored results are shared across customers.
They do not include who asked, your account, your API key or your payment details.
Parameters that identify you or a session, such as cookies, are removed before anything is
stored. We do not keep or reuse results of requests that carry your own login, such as a
session cookie you pass to us.

Stored rows can contain personal data that others published, such as business contact
details or public reviews. The section on data collected from web sources applies to them
too.

## Use and retention

We use this information to fulfil orders, provide downloads and support, process refunds,
prevent fraud and keep required records. We do not sell your order brief for advertising.
Orders and task records are kept as needed for these purposes and legal obligations.
Download links can expire. Contact us to request access or deletion; records required by law
may need to be retained.

`[NEW — needs publishing]` AI channel retention specifics:

- Extraction rows are retrievable for **24 hours** after a job finishes, then they age out of
  the delivery store.
- Billing ledger entries (rows delivered, amounts captured) are retained as long as required
  for accounting and dispute resolution.
- Server logs carry hashed account identifiers only and rotate within weeks.
- Stored results are kept long term as a reference for repeated requests. They are only used
  to answer requests within the maximum age described in the terms, which is at most 7 days;
  older rows are never served. Backup copies are kept for up to 30 days.

## Analytics

Where Google Analytics or Tag Manager is enabled on the shop website, we record page visits,
button clicks and purchase-flow events. We do not include checkout emails, order briefs or
card numbers in those events. Google may process IP addresses and cookies.
`[NEW — needs publishing]` The API endpoints themselves (`ai.opendata.best`) do not run any
advertising analytics.

## Data collected from web sources on your behalf

`[NEW — needs publishing]` Rows delivered to you originate from publicly accessible pages of
third-party websites. These rows can themselves contain personal data published by others
(for example business contact details or public reviews). You are responsible for having a
lawful basis for your use of that data; see the acceptable-use policy. We do not
re-identify, enrich across sources, or sell the raw tables.

## Contact

For access, correction or deletion requests, or any privacy question about the AI channel:
**kane@opendata.best**.
