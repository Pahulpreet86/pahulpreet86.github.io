Personal Blog

## Theme

Visual design ported from [Jekyll Serif](https://github.com/zerostaticthemes/jekyll-serif-theme), adapted for a blog.

The stylesheet source lives in `_theme-src/scss/` (mirrors Serif's own `_sass/` layout). It's compiled
to a plain, committed `assets/css/style.css` with [Dart Sass](https://sass-lang.com/dart-sass/) rather than
Jekyll's built-in Sass converter, because the Bootstrap 5 source it imports needs modern Sass features that
GitHub Pages' default Jekyll builder can't compile. After editing anything under `_theme-src/scss/`, rebuild with:

```
npx sass _theme-src/scss/style.scss assets/css/style.css --style=compressed --no-source-map
```

and commit the regenerated `assets/css/style.css`.
