# tharuka.xyz

Personal site of Tharuka Sarathchandra, plus **Wizard LK**, a learning hub for software engineering, AI and data series.

Built with Jekyll and served by GitHub Pages; there's no server and no build step to run yourself.

| Path | What it is |
|------|------------|
| `index.html` | Home page. Content comes from `_data/experience.yml`, `_data/projects.yml`, `_data/skills.yml`. |
| `learn/` | Learning hub pages (home, all articles, series pages). |
| `_articles/` | Articles, written in Markdown. |
| `wizardlk.html` | `tharuka.xyz/wizardlk` opens wizardlk.com. The addresses of the community are in `_config.yml`. |
| `_data/series.yml` | The list of series. |
| `assets/` | CSS and JS (no frameworks). |
| `docs/` | How to write articles and set up `learn.tharuka.xyz`. Not published. |
| `tools/` | `make_og_covers.py` turns an article cover into a 1200x630 link-preview image. Not published. |
| `images/og/` | Link-preview images (Open Graph) for WhatsApp, LinkedIn, X and search. |

- To add an article, see [docs/writing-articles.md](docs/writing-articles.md).
- To put the hub on a subdomain, see [docs/subdomain-setup.md](docs/subdomain-setup.md).
