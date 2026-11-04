# Static hosting: GitHub Pages and Cloudflare Pages

This repository is structured as a static site at the repository root:

- `index.html` is the site root.
- `404.html` is the static fallback page.
- `support/index.html` is the age-gated support page.
- `support/about.html` and `support/thank-you.html` are HTML destination pages for informational and completion flows.
- `support/favicon.svg` is the symbol-based favicon: a cloud with smart-glasses lenses, not a letter.
- `support/assets/` contains the simple promotional illustrations.

For GitHub Pages, publish the repository root with no build step. For Cloudflare Pages, use the repository root as the output directory and leave the build command empty unless the hosting configuration requires one.

All local navigation actions point to HTML documents. External provider buttons intentionally open the provider's own checkout or sponsorship HTML page. Payment approval redirects to `support/thank-you.html` rather than displaying a plain-text browser alert.

Before going live, configure the site's custom domain, HTTPS, CSP, provider terms, privacy policy, and age/consumer-protection disclosures. Third-party payment scripts and embeds may require CSP allowlisting and can change independently of this repository.
