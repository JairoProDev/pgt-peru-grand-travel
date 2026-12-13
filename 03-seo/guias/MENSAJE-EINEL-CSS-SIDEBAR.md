# Mensaje para Einel — CSS maestro + bug sidebar

Einel, dos cosas técnicas del cutover tours:

1) **Bug layout:** en tours como `/discover-magic-amazon-rainforest-4-days` el sidebar (Request Quote / We Accept) **tapa el texto** del itinerario. El main content necesita grid/max-width para no ir de borde a borde bajo el sticky card. En Mis tours (ej. Humantay) validar lo mismo.

2) **CSS clases `pgt-*`:** estoy migrando tabs con HTML estructurado (checks ✓/✗, grid 2 cols, acordeón `<details>`). CSS listo en:
`03-seo/datos/wp-export-tours-jairo/_shared/tour-maestro-styles.css`
¿Puedes meterlo al theme una vez? Así no dependemos de `<style>` inline en cada tab.

Tour piloto oro: http://147.135.114.64/tour/humantay-lake-full-day
Tabs: Overview · Itinerary · Included · Pricing · What to Bring
