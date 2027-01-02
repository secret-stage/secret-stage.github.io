# Secret Stage website

Plain HTML, no build step. English first, Spanish with the button.

- Links: edit `config.js`.
- Publish: push to a public repo, then Settings → Pages → Deploy from a branch → `main` / root.
- New tested chip: in `index.html`, change its `g:'try'` to `g:'ok'`.

- Guide: `guide.html`, texts in `guide-lang.js`, consoles in `systems.js`.
- First release: put the link in `download` in `config.js`. The download buttons appear and the "in development" notes go away.
- Tools: `tools.html`, texts in `tools-lang.js`. Put the download links in `boxTool`, `apk` and `biosTool` in `config.js`.
- Before every commit: `python3 stamp.py`.
