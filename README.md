# Curio Mechanics

Engineering the unexpected. The website for 40 original 3D-printable robots.

It is a plain static site. Open `index.html` to view it.

**To update it,** keep this folder next to the `Cybot Robot` folder and run `python tools/update.py` (it needs Python with Pillow). It refreshes changed pictures, rebuilds `index.html` and lists any robots that aren't on the site yet.

The words and the list of robots are in `tools/page.py`. Don't edit `index.html` by hand, because the next update would overwrite it.

| Path | What it is |
|---|---|
| `index.html`, `style.css`, `script.js` | The page |
| `tools/` | Scripts that make the page and its pictures |
| `assets/pull/` | 24 frames for each pull-apart scene |
| `assets/studio/`, `assets/motion/` | Studio pictures and animations |
| `assets/cut/`, `assets/detail/` | Cut-out robots and close-ups |
| `assets/roam/` | Robots that fly and run around the page |
| `assets/photos/` | Photos of real printed parts |
| `assets/logo-mark.svg` | The CM mark |

© 2026 Curio Mechanics. The Archivo typeface is used under the SIL Open Font License.
