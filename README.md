# Ary Zar — Resume Site

Static HTML/CSS/JS personal resume site, pulled from the Claude Design
prototype ("Ary Zar Resume Design", project `acee15f7-d7c7-40db-95d3-ce47e70f4bff`)
and converted into a plain, framework-free static site.

## Structure

```
index.html        Resume page markup
css/styles.css     Design-system tokens & shared component classes ("Modernist")
css/resume.css     Page-specific layout, responsive, and print rules
js/main.js         Print button behavior
assets/            Images / favicon (empty for now)
```

## Local preview

```
python3 -m http.server 8000
```

Then open http://localhost:8000

## Notes

- Converted from the Claude Design `.dc.html` prototype format: DC-runtime
  wrapper markup (`<x-dc>`, `<helmet>`, `sc-if`, `style-before`/`style-hover`
  attributes, the `{{ print }}` binding) was replaced with plain HTML/CSS/JS
  equivalents. Visual design is unchanged.
- Content has not yet been fact-checked against source-of-truth — that's the
  next pass.
