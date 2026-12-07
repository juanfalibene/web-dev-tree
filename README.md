# web-dev-tree

**Web Dev Tree** is a clean, lightweight Linktree-style directory designed for web developers and UX/UI designers to share and filter curated resources by category.

> **Project Status (Archived Static Edition — Dec 2026):**  
> The live site has been migrated from WordPress to a static HTML + JSON architecture hosted on GitHub Pages (`docs/`), while still receiving **1 AI-curated resource every week** via GitHub Actions (`scripts/curator_bot.py`).  
> The original WordPress theme remains available here and in `dist/webdevtree-wp-theme.zip` for anyone who wants to install or adapt it.

## Features (WordPress Theme)

- **Custom Post Type (`resource`)**: Manage external links with title, excerpt, and `_external_link` meta field.
- **Custom Taxonomy (`category_resource`)**: Dynamic color-coded category filtering in pure vanilla JS.
- **Responsive Design**: Clean, minimal layout with mobile navigation.
- **Customizer Options**: Footer link, label, and profile image customization.
- **Resource Submission Template**: Optional front-end submission form (`template-submit-resource.php`).

## Installing the WordPress Theme

1. Download `dist/webdevtree-wp-theme.zip` (or clone this repository).
2. In your WordPress admin, go to **Appearance → Themes → Add New → Upload Theme** and upload the ZIP (or copy the theme folder into `wp-content/themes/`).
3. Activate **Web Dev Tree** and create **Resources** with **Categories**.

## Static Edition & Weekly AI Bot (`docs/` + `scripts/`)

- `docs/data/resources.json`: Master JSON dataset of curated resources.
- `scripts/build_static.py`: Rebuilds `docs/index.html` from `docs/data/resources.json`.
- `scripts/curator_bot.py`: Weekly RSS + Gemini curator. Supports `PUBLISH_MODE=static` (default, updates `docs/data/resources.json` and rebuilds `docs/index.html`) as well as `wp` or `both`.
- `.github/workflows/ai_curation.yml`: Runs every Monday to curate 1 resource and commit the updated static site.
- `.github/workflows/deploy_pages.yml`: Deploys `docs/` to GitHub Pages.

## Suggesting a Resource

Instead of a database-backed form, suggestions are handled via [GitHub Issues](https://github.com/juanfalibene/web-dev-tree/issues/new) or Pull Requests.

## License

This project is licensed under the MIT / GPLv2+ compatible terms — see [LICENSE](LICENSE) and [style.css](style.css) for details.
