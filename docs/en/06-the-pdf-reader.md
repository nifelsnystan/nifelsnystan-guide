## 6. PDF reader

On the PDF tab you read your pattern PDF. Each project can have its own PDF.

- **Upload PDF** / **Replace PDF** / **Remove PDF**.
- **Page thumbnails** at the top – tap a page to jump straight to it with the full page visible. Use ‹ › to flip pages.
- **Zoom:** − and + buttons, and tapping the percentage resets to 100%. In fullscreen you can also pinch with two fingers.
- **Show tools / Hide tools:** Tools are hidden by default to maximize reading space. Tap **Show tools** to reveal marker lines, color softening, and export options.
- **Fullscreen** gives even more room. Tap **✕ Close** to exit.
- **Lines:** a yellow vertical and a burgundy horizontal marker line with small yarn-ball handles. Drag them to mark your place. Lines remember their position per page. **Lines** toggles them on/off and **Softer lines** makes them subtler.
- **Softer colors** reduces contrast on the page or chart.
- **My chart** (the toggle at the top) displays your project chart inside the reader, where you can also save it as PDF or image.
- **Import from Ravelry library:** When importing a pattern from your Ravelry library, every file under `volume_attachments` is listed (such as separate language PDFs), and each attachment is resolved via its `product_attachment_id` using `POST /product_attachments/{id}/generate_download_link.json` (with `/volumes/{id}/generate_download_link.json` as a fallback). The Android app fetches the file directly, while the web app tries Ravelry directly first and falls back to a CORS proxy when needed (the first download after idle time can take up to about a minute).
