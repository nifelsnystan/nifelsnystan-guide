## 6. PDF Reader

On the PDF tab you read your pattern PDF. Each project can store its own PDF.

- **Upload PDF** / **Replace PDF** / **Remove PDF**.
- **Page thumbnails** at the top – tap a page to jump straight to it. The ‹ › arrows turn pages.
- **Zoom:** − and + buttons, and the center number resets to 100%. In fullscreen you can also pinch to zoom.
- **Show tools / Hide tools:** tools are hidden by default to maximize reading space. Tap **Show tools** to reveal marker lines, color adjustment, and export.
- **Fullscreen** gives even more room. Tap **✕ Close** to return.
- **Lines:** a yellow vertical line and a burgundy horizontal line with small yarn-ball handles. Drag them to mark your spot. Positions are remembered per page. **Lines** toggles them on/off and **Softer lines** makes them subtler.
- **Softer colors** lowers contrast/saturation on the page or chart.
- **My chart** (switcher at the top) opens the project's chart inside the reader, where you can also save it as PDF or image.
- **Import from Ravelry library:** when importing a pattern from your Ravelry library, all files under volume_attachments (such as separate language PDFs) are listed, and each attachment is fetched via its product_attachment_id against POST /product_attachments/{id}/generate_download_link.json (falling back to /volumes/{id}/generate_download_link.json). The Android app downloads directly, while the web app tries Ravelry first and falls back to a CORS proxy when needed (the first wake-up request can take up to about a minute).
