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

and commit the regenerated `assets/css/style.css`. Use Dart Sass **1.x** (e.g. 1.109); Dart Sass 2.x removed the
legacy colour functions that the vendored Bootstrap 5.3 source still calls, so the build fails there.

## Home page

The hero copy (greeting, tagline, bio paragraphs) lives under `hero:` in `_config.yml`. Social links come from
`_data/social.json`. The Explore cards pull their counts from `site.posts`, `site.papers` and `site.books`.

## Post cover images and metadata

Every post has its own cover in `assets/images/heroes/<slug>.png`, drawn by code from the post title and
categories (no image generators). After adding a post, run (needs `pip install pillow`):

```
python3 _tools/hero_covers.py
```

It creates covers only for posts that lack one and sets `image:` in their front matter. Pick or change a post's
motif in `FAMILY_BY_SLUG` in that script. Before committing new images or PDFs, strip their metadata (EXIF, XMP,
IPTC, C2PA content credentials, comments) and confirm nothing is left:

```
python3 _tools/strip_metadata.py && python3 _tools/strip_metadata.py --check
```

PDF stripping needs `pip install pikepdf`.

## Local preview

Without Bundler, the vendored gems still work with the system Ruby:

```
JEKYLL_NO_BUNDLER_REQUIRE=true GEM_HOME=$PWD/vendor/bundle/ruby/2.7.0 GEM_PATH=$PWD/vendor/bundle/ruby/2.7.0 \
  ruby vendor/bundle/ruby/2.7.0/bin/jekyll serve
```
