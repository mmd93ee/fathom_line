# The Fathom Line

A small static archive of The Fathom Line articles on maritime cyber security, published with GitHub Pages.

## Layout

- `src/` holds the article text as markdown, each with a short header (title, slug, order, standfirst).
- `assets/` holds the stylesheet and favicon.
- `build.py` turns `src/` and `assets/` into the finished site.
- `docs/` is the built site that GitHub Pages serves. Do not edit it by hand; rebuild instead.

## Publishing

In the repository, open Settings, then Pages. Under Build and deployment choose Deploy from a branch, select `main` and the `/docs` folder, and save. The site then appears at https://mmd93ee.github.io/fathom_line/ within a minute or two.

## Custom domain

To use a subdomain alongside cybercrime.whizzam.net, enter it under Custom domain in the Pages settings, add a CNAME record at your DNS provider pointing to `mmd93ee.github.io`, and tick Enforce HTTPS once the certificate is issued. Then rebuild with `BASE_PATH=/` so the 404 page links correctly, and commit the result.

## Editing

Edit the markdown in `src/`, then run:

```
pip install markdown
python3 build.py src docs
```

Commit both the `src/` change and the rebuilt `docs/` folder.
