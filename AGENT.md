# Maintenance guide

- Edit lessons.txt in UTF-8. Each A–L pair contains Chinese followed by English. Fields separated by | are key, question title, discipline, term, definition, introduction, example, prediction and reasoning. Mark the term once in the introduction with braces. Keep the two languages aligned.
- Describe a familiar observation before naming an idea. Explain units and assumptions. Avoid relying on later lessons. Give each prediction a reasoned answer. Preserve the five tracing questions and the PDF system order.
- build.py generates both Markdown trees and TOML configs, builds Chinese first and English under /en/. Use Python 3.12 or newer. Do not hand-edit generated files. Keep inserted HTML trusted and escape special characters in attributes.
- Shared interactions and illustrations live in assets/. Check both languages under a project subpath, keyboard dismissal, clipboard fallback, search and narrow screens. At 50 percent the lab should end at 5 cm. At 200 percent the gap alternates signs.
- Run the README build before publishing. The workflow deploys site/ on main. Never commit credentials or the source PDF.
