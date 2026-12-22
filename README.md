# yorbrowser.com

The website of [Yor](https://github.com/yorbrowser/yor), a browser for Windows and Linux with its tabs in a sidebar.

It is a static site, in English and French, with no dependency: a Python script writes the pages.

    python3 build.py     # writes dist/ and nginx.conf
    python3 check.py     # titles, descriptions, links, languages, structured data
    docker build -t yor-site . && docker run --rm -p 8080:80 yor-site

| File | What |
|---|---|
| `data.py` | What changes with a release: version, files, the table of features, the shortcuts |
| `pages.py` | The words of every page, in both languages |
| `build.py` | The pages' frame, their structured data, the sitemap |
| `static/` | Styles, script, fonts, pictures |
| `images.sh` | Turns pictures of the app into the site's |
| `og/` | The pictures shown when a page is shared |

For a release: change `data.py`, write the news in `pages.py`, run both scripts, and push.

Once deployed, `python3 indexnow.py` tells Bing which pages are new.

The code is under the MIT licence. The fonts, Gabarito and Inter, are under the SIL Open Font License, in `static/fonts`.
