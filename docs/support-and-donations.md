# Support and donations

The optional `support/index.html` page adds an age-gated support area for FedPromptly/Git-FED. It includes links or widgets for PayPal subscriptions, GitHub Sponsors, Ko-fi, Buy Me a Coffee, NOWPayments, Stripe, and Patreon.

## Important behavior

- The page uses a local 18+ self-attestation gate before loading payment widgets or revealing controls.
- This is not legal age verification and does not replace provider, jurisdiction, tax, consumer-protection, or payment-compliance requirements.
- Payment processing happens on third-party provider infrastructure. The project does not receive card numbers or crypto keys.
- PayPal, Stripe, Ko-fi, and other external scripts are loaded only after age confirmation.
- The Patreon URL from the project notes is represented as an external link without copying its OAuth state or query parameters into the page.

## Before publishing

1. Verify ownership of every payment account and that the plan IDs, campaign IDs, and handles point to the intended recipient.
2. Review recurring subscription terms, cancellation flow, refunds, taxes, age restrictions, and required disclosures.
3. Add a privacy policy, terms of support, contact address, and jurisdiction-appropriate donation language.
4. Use a content-security policy and an approved third-party script allowlist when hosting this page.
5. Replace public provider identifiers if any account is changed. Never put secret keys, webhook signing secrets, OAuth tokens, or card data in this repository.
6. Test every provider in its own sandbox/test mode before publishing live payment controls.

The page is a static integration example, not a payment backend or a guarantee that any provider widget remains compatible.
