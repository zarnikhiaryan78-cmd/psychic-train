# Ary Zar — Resume Site

Static HTML/CSS/JS personal resume site, pulled from the Claude Design
prototype ("Ary Zar Resume Design", project `acee15f7-d7c7-40db-95d3-ce47e70f4bff`)
and converted into a plain, framework-free static site.

**Live site:** https://zarnikhiaryan78-cmd.github.io/psychic-train/

## Structure

```
index.html         Resume page, English (semantic HTML, h1→h2→h3 hierarchy)
de/index.html      German version (Lebenslauf)
fa/index.html      Farsi version (RTL, Vazirmatn)
css/styles.css     Design-system tokens & base styles ("Modernist")
css/resume.css     Page layout, responsive, and print rules
css/rtl.css        RTL overrides for the Farsi page
js/main.js         Print / Save PDF button
resume.json        Machine-readable resume (JSON Resume standard)
llms.txt           AI-assistant-facing summary of verified facts
sitemap.xml        Sitemap with hreflang alternates
robots.txt         Crawl policy + sitemap pointer
assets/            favicon, og-image, QR code, vCard, EN/DE/FA PDFs
docs/              60-second video intro script
.github/           Workflow that regenerates the PDFs on every push
```

## Local preview

```
python3 -m http.server 8000
```

Then open http://localhost:8000

## Deployment

Deployed via GitHub Pages from the `gh-pages` branch. To publish an update,
merge/push the changed files to `gh-pages`.

## Design notes

- Converted from the Claude Design `.dc.html` prototype: DC-runtime wrappers
  (`<x-dc>`, `<helmet>`, `sc-if`, `style-*` attributes, `{{ print }}` binding)
  were replaced with plain HTML/CSS/JS. Layout and typography unchanged.
- Accent color is the prototype's **navy** option (`#1d3a5f`), which passes
  WCAG AA (10.4:1 on the off-white background). The prototype's red default
  (`#ec3013`) sits at ~3.8:1 and fails AA for small text. To switch back,
  edit `--color-accent` at the top of `css/resume.css`.
- Print stylesheet keeps the two-column layout and compact spacing so the
  page prints as a clean 2-page PDF (use the "Print / Save PDF" button).
- Structured data: schema.org Person/Book JSON-LD on every page, plus
  `resume.json` and `llms.txt` so AI screeners and assistants read the
  owner-verified facts instead of guessing.
- The downloadable PDFs are regenerated automatically by the
  `refresh-pdfs.yml` workflow whenever `gh-pages` changes.
