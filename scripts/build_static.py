import html
import json
import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS_DIR = os.path.join(BASE_DIR, "docs")
DATA_PATH = os.path.join(DOCS_DIR, "data", "resources.json")
OUT_HTML = os.path.join(DOCS_DIR, "index.html")


def build_html(data: dict) -> str:
    meta = data.get("meta", {})
    categories = data.get("categories", [])
    resources = data.get("resources", [])
    cat_by_slug = {c["slug"]: c for c in categories}

    total = len(resources)
    site_title = html.escape(meta.get("title", "Web Dev Tree"))
    site_desc = html.escape(
        meta.get("description", "Curated web development & UX/UI resources")
    )

    # Category filter items (only categories that have at least 1 resource)
    used_slugs = {slug for r in resources for slug in r.get("categories", [])}
    cat_items_html = [
        f'        <li class="category" id="all"><a href="#">All ({total})</a></li>'
    ]
    for cat in categories:
        slug = cat["slug"]
        if slug not in used_slugs:
            continue
        cid = cat["id"]
        name = html.escape(cat["name"])
        cat_items_html.append(
            f'        <li class="category cat-{cid}" id="{html.escape(slug)}">'
            f'<a href="#">{name}</a></li>'
        )

    # Resource nodes grouped by category (matching tree-list.php structure)
    node_items_html = []
    for cat in categories:
        slug = cat["slug"]
        cid = cat["id"]
        cat_resources = [
            r for r in resources if slug in r.get("categories", [])
        ]
        for r in cat_resources:
            r_title = html.escape(r["title"])
            r_desc = html.escape(r.get("description", ""))
            r_link = html.escape(r["link"], quote=True)
            span_html = f"<span>{r_desc}</span>" if r_desc else ""
            node_items_html.append(
                f'        <li class="node {html.escape(slug)} cat-{cid}">\n'
                f'          <a href="{r_link}" rel="noopener noreferrer" target="_blank">\n'
                f'            {r_title}{span_html}\n'
                f'          </a>\n'
                f'        </li>'
            )

    issue_url = (
        "https://github.com/juanfalibene/web-dev-tree/issues/new"
        "?title=Resource+suggestion%3A+&body=Title%3A%0AURL%3A%0ACategory%3A%0ADescription%3A"
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{site_title} — {site_desc}</title>
  <meta name="description" content="{site_desc}" />
  <link rel="stylesheet" href="style.css" />
  <link rel="stylesheet" href="static.css" />
</head>
<body class="webdevtree">
  <header class="main-header">
    <a href="./" class="logo">
      <h1 class="title" rel="home">{site_title}</h1>
    </a>
    <p class="description">{site_desc}</p>
    <nav class="main-nav">
      <button class="mobile-menu-toggle" type="button">Menu</button>
      <ul class="nav-links">
        <li><a href="{html.escape(issue_url, quote=True)}" target="_blank" rel="noopener noreferrer">Suggest Resource (GitHub)</a></li>
        <li><a href="https://github.com/juanfalibene/web-dev-tree" target="_blank" rel="noopener noreferrer">WP Theme &amp; Source</a></li>
        <li><a href="https://juanfalibene.com" target="_blank" rel="noopener noreferrer">Blog &amp; Contact</a></li>
      </ul>
    </nav>
    <div class="archive-notice" role="note">
      <strong>Archived Static Edition:</strong> Migrated from WordPress to static HTML + JSON.
      Updated weekly with 1 AI-curated resource via GitHub Actions.
    </div>
  </header>

  <main class="main-container">
    <section class="tree-list">
      <ul class="categories">
{chr(10).join(cat_items_html)}
      </ul>
      <ul class="tree" id="resources-list">
{chr(10).join(node_items_html)}
      </ul>
    </section>
  </main>

  <footer class="main-footer">
    <a href="https://juanfalibene.com" target="_blank" rel="noopener noreferrer">
      <img src="images/juanfalibene_profile.svg" alt="Juan Ignacio Falibene" class="img-profile" />
      juanfalibene.com
    </a>
  </footer>

  <script src="assets/js/script.js"></script>
</body>
</html>
"""


def main():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    rendered = build_html(data)
    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(rendered)

    print(f"Built {OUT_HTML} with {len(data.get('resources', []))} resources.")


if __name__ == "__main__":
    main()

