# Wimmi website

## Edit the page

GitHub Pages builds this Jekyll site automatically from the default branch. Text is in `_data/de.yml` and `_data/en.yml`; edit the matching value in both files to update German and English. The layout and responsive styles live in `_layouts/` and `assets/style.css`. German pages live in `de/`, English in `en/`; `/` redirects to `/de/`. The client's original mockup and logos are in `assets/example/`.

Pictures: put optimized `.webp` images (around 200 KB) in `assets/img/`, then set `hero_image` / `about_image` and their `_alt` texts in both `_data/*.yml` files. They currently point to `assets/img/placeholder1.svg` (hero) and `placeholder2.svg` (about); overwrite those files or change the paths. Feature-card icons are chosen per card with `icon:` (`bike`, `people`, `heart`); the SVGs live in `_includes/icon.html`.

## Contact form setup

1. Create a Web3Forms access key for the client's inbox.
2. Set `web3forms_key` in `_config.yml` to that key. The key is visible in the generated page by design; restrict it to the published domain in Web3Forms.
3. `email` in `_config.yml` (`hello@wimmi.eu`) is the visible mailto fallback; the Web3Forms key must be registered for the same address.
4. Test a real submission and confirm it arrives. Until configured, the form displays a message and the `mailto:` fallback is available.

Costs: the Web3Forms free tier covers 250 submissions per month. Beyond that you need a paid Web3Forms plan or a different solution (about 162 € per year).

Review the privacy policy against Web3Forms' current terms and complete every marked legal placeholder before launch.

## Publish

Enable GitHub Pages for the default branch and repository root. The current `baseurl` is `/Wimmi-one-pager` for the project Pages URL. For a custom domain, add the domain in Pages settings, add its DNS records, set `url` and clear `baseurl` in `_config.yml`, and add the domain to a root `CNAME` file. Wait for DNS and HTTPS provisioning, then test the final URL.

Generate a static QR code only after the final URL is live. Test it on multiple phones and include the short URL in print as a fallback.

## Local preview

Install Ruby, run `bundle install`, then `bundle exec jekyll serve`. GitHub Pages can build this site without a local Ruby setup.

To check generated pages after a build, run `python3 _tests/check_site.py`.
