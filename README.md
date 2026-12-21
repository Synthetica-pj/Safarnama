# Safarnama

A static travel website with one server function: the chat helper.

| Folder | What it holds |
| --- | --- |
| `HTML/pages/` | Every page. Trip pages are named by ID, for example `PK1.html`. |
| `CSS/`, `JS/` | Styles and browser scripts |
| `ASSETS/images/` | Photos and route maps |
| `PYTHON/` | `chat.py` (needs `GEMINI_API_KEY` on Vercel) and `catalog.json`, the trip list it reads |

`vercel.json` connects web addresses such as `/packages/PK1` to these folders.

**Run it:** `npx vercel dev`

**Add a blog:** copy `HTML/pages/blogs/articles/blog-6.html` to `blog-7.html`, edit it, and add a card in `blog-list.html`.

**Change a trip:** edit its card in `catalog.html`, its page, `home.html` if featured, and `PYTHON/catalog.json`.

**After editing CSS or JS:** raise the `?v=` number in the pages.
