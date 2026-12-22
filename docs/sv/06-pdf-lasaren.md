## 6. PDF-läsaren

På fliken PDF läser du mönstrets PDF. Varje projekt kan ha en egen PDF.

- **Ladda upp PDF** / **Byt PDF** / **Ta bort PDF**.
- **Sidminiatyrer** högst upp – tryck på en sida för att hoppa dit så att hela sidan syns. Pilarna ‹ › bläddrar mellan sidorna.
- **Zoom:** knapparna − och +, och siffran i mitten återställer till 100 %. I helskärm kan du också nypa med två fingrar.
- **Visa verktyg / Dölj verktyg:** Verktygen är dolda som standard för att ge maximal läsyta. Tryck **Visa verktyg** för att fälla fram linjer, färgjustering och export.
- **Helskärm** ger ännu mer plats. Tryck **✕ Stäng** för att gå tillbaka.
- **Linjer:** en gul lodrät och en vinröd vågrät markeringslinje med små nystan som handtag. Dra dem för att markera var du är. Linjerna minns sin plats per sida. **Linjer** slår på och av dem och **Mjukare linjer** gör dem svagare.
- **Mjukare färger** sänker färgstyrkan på sidan eller diagrammet.
- **Mitt diagram** (växlaren högst upp) visar projektets diagram i läsaren. Där kan du också spara det som PDF eller bild.
- **Hämta från Ravelry-bibliotek:** När du hämtar ett mönster från ditt Ravelry-bibliotek visas samtliga filer under `volume_attachments` (till exempel separata språkversioner av PDF:en), och varje bilaga hämtas via sitt `product_attachment_id` mot `POST /product_attachments/{id}/generate_download_link.json` (med `/volumes/{id}/generate_download_link.json` som reserv). Android-appen hämtar filen direkt, medan webbappen provar direkt mot Ravelry först och använder en CORS-proxy som backup vid behov (första hämtningen efter vila kan ta upp till cirka en minut).
