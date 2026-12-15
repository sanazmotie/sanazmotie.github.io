# Sanaz Motie – personal website

Static multi-page site (HTML, CSS and a little JavaScript) for GitHub Pages. No server or build step needed to host it.

Pages: Home, About, Research, Projects (case studies in `projects/`), Experience, Competitions.

## Editing

- All text lives in `build.py`. Edit it, then run `python3 build.py` to regenerate every page with the same header and footer.
- Photos: `assets/img/`. Videos: `assets/video/`. PDFs: `assets/files/`.
- Styles: `css/style.css`. Navigation, page transitions and the two animations (SLAM map, humanoid walking): `js/main.js`.

## Preview locally

Run `python3 -m http.server` in this folder and open http://localhost:8000.
