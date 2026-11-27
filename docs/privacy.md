# OpenData Best — Privacy Policy (draft for the AI channel)

> **Status of this document**: DRAFT prepared 2026-11-28 for marketplace submissions
> (Claude connector directory, ChatGPT app directory, AWS Marketplace, GitHub MCP Registry).
> The canonical published version lives at
> [shop.opendata.best/pages/privacy](https://shop.opendata.best/pages/privacy).
>
> **Gap analysis vs. the live shop page** — the sections marked `[NEW — needs publishing]`
> do not yet exist in the shop's published privacy text (source:
> `apps/web/app/i18n/static-docs.json` in the opendata-shop repository) and must be added
> there before submitting to platforms that check the privacy URL against the service
> described. Everything unmarked is already covered by the published text.

Service name: OpenData Best MCP / AI data channel (`ai.opendata.best`).
Store name: OpenData Shop. Service and privacy enquiries: **kane@opendata.best**.

## Information we collect

We collect contact and checkout email, order and payment references, your collection
requirements, and device/IP information used for security. Payment providers process
payment credentials; we do not store full card numbers.

`[NEW — needs publishing]` For the AI channel specifically we also store:

- **API key hashes.** Your `odk_...` keys are stored as hashes; the plaintext key is shown
  once at creation. Logs carry only a short hash of the key or account, never the key itself.
- **Wallet and usage records.** Balance, top-up references (PayPal / USDT / USDC-Base / Wise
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

`[NEW — needs publishing]` When you connect an AI assistant (Claude, ChatGPT, Cursor, VS Code
or another MCP client) to `ai.opendata.best`:

- The assistant sends tool calls on your behalf, containing the parameters you asked for
  (for example a city, a keyword, a URL).
- We do **not** receive your conversation with the assistant, your prompts as a whole, or
  any files the assistant can access — only the specific tool-call arguments.
- We do not use your job parameters or results to train models, and we do not sell your
  briefs or usage patterns for advertising.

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
