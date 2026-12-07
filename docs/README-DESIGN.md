# Build your own chart

The Grand Line is a profile layout built with Markdown and static SVG. No custom CSS, JavaScript, web fonts, or stats API is needed for the charts to render on GitHub.

1. Create an empty public repository named exactly like your GitHub username. Put the layout in its root `README.md` and copy `assets/atlas/`.
2. Edit the SVG source in a text editor or vector editor. Start with `grand-line.svg`, then relabel `project-routes.svg` and `research-instruments.svg`. The route numbers match the clickable text links just beneath the map.
3. Replace the activity image with your own dated calendar or remove it and link your live GitHub calendar. Never copy another profile’s activity counts, PRs, or visitor count.
4. Swap in your own illustration or GIF, update the alt text, and remove any cards you don't need. Character art, logos, and third-party icons are not part of the reusable layout; use assets you have permission to reuse. See [asset sources](../assets/atlas/ASSETS.md).
5. Inspect the rendered README in GitHub, not just a Markdown editor. Check light mode, dark mode, and a narrow viewport. Verify the project links, release links, and exact pull request statuses.

## Palette

| Color | Hex | Role |
| :--- | :--- | :--- |
| Midnight | `#101E2A` | The chart background |
| Paper | `#F4EBD5` | Primary text |
| Sea glass | `#75E2CF` | Route lines and highlights |
| Straw gold | `#F5CB75` | Compass, landmarks, and Gotham |
| Coral | `#FF856E` | Secondary route markers |

The artwork's 880-pixel viewbox lets GitHub scale it to the available column width. Keep the essential facts in regular HTML/Markdown with descriptive alt text on every image so the page still works without the artwork.
