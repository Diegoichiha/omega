# Omega Superior Maintenance — Propuesta Home

Preview local: `omega-home` en `.claude/launch.json` → http://localhost:5250

## Base
- Estructura tomada de FormWise (Webflow): hero full-bleed con frase repartida, intro + 4 features, split de 2 paneles, tabs de servicios (lista / imagen / texto), sección oscura de "proyectos" → aquí **Sectores**, proceso en 3 pasos, cifras, CTA con tarjeta de contacto, footer oscuro.
- Marca (muestreada del logo 2026): navy #04223F, slate #4D5563, mist #B9C6DC, teal #00A4A9, naranja #F15A29 → óxido #8E3A26. Las 3 barras inclinadas del logo son el recurso gráfico (eyebrows, tabs, ruta de carrera, footer).
- Tipografía: Funnel Display + Funnel Sans (misma familia de la plantilla).
- Copy en inglés (cliente en Ontario), basado en el cuestionario. CTA principal = **View Qualifications**; secundario = email para cotizar.
- Pedido del cliente: sin videos ni imágenes en movimiento, sin carruseles automáticos → solo un fade suave al entrar y tabs por clic. Cada sección enlaza a su página interna.

## Sitio multipágina (build.py)
- Cada página vive en `src/pages/*.html` (empieza con un JSON de title/description/nav). Para regenerar: `python build.py`, que escribe los `.html` en la raíz.
- **No editar los `.html` de la raíz a mano**: se sobrescriben. El header (menú + submenús), el CTA y el footer están en `build.py`, junto con las listas SERVICES, INDUSTRIES y AREAS.
- Páginas: index (Home), services, industries, about (incluye #credentials y #careers), service-areas y contact.
- Cada industria y cada ciudad tiene su propia página (V2). Se generan desde `content.py` con plantillas de `build.py`; para cambiar sus textos se edita `content.py`.
  - Industrias: condo-cleaning-services, apartment-building-cleaning, office-cleaning-services, industrial-facility-cleaning, medical-office-cleaning, shopping-centre-cleaning (.html)
  - Ciudades: commercial-cleaning-toronto, -mississauga, -oakville, -hamilton, -london-ontario (.html)
  - industries.html y service-areas.html quedan como páginas hub que enlazan a cada una. Services sigue siendo una sola página con anclas, como indica la V2.
- Los FAQ de Medical Offices y Shopping Centres usan respuestas generales del Excel, porque el documento no trae preguntas específicas para esas industrias.
- El formulario de Contact no tiene backend: abre el correo del visitante con el mensaje armado para info@omegamaintenance.ca. Para envío real hace falta un servicio (Formspree, Netlify Forms o el hosting final).

## Blog
- `blog.html` (listado con destacado, filtros por categoría y cuadrícula) + un artículo por post, con el mismo slug del sitio actual: office-cleaning-company, novel-coronavirus-2019-ncov-action-plan, neutral-cleaner-and-floor-maintenance, wet-floor-safety (.html).
- Los 4 artículos son el texto original del cliente; solo se dividieron en párrafos y subtítulos y se corrigieron errores evidentes. Imágenes en assets/blog/.
- Para agregar un artículo: sumar un dict en `blog.py` y correr `python build.py`.

## About
- Basado en el About del sitio actual ("Cleaning Service Professionals", rango de servicios, alianza con ARS y testimonios). Año y región según el cuestionario (2014, Ontario). Sin bios del equipo, como pide el cuestionario.

## Arquitectura SEO (Excel "V2 Rev - Site Architecture", Drive 1cqHW4v_…)
- El Home apunta a "commercial cleaning services" (4,400/mes CA) y como apoyo a "janitorial services". Esas keywords están en title, meta, H1 y en el titular de Services.
- Menú según la V2: Services · Industries Served · Service Areas · About · Contact. Careers y Privacy Policy van en el footer. "View Qualifications" sigue como CTA del header porque así lo pidió el cuestionario.
- Industries Served (6): Condominiums, Apartment Buildings, Commercial & Office Buildings, Industrial Facilities & Warehouses, Medical Offices, Shopping Centres.
- Service Areas: Toronto & GTA, Mississauga, Oakville, Hamilton, London.
- Services (V1 + FAQ): Janitorial & Office Cleaning, Superintendent (con relevo), Building Maintenance, Commercial Carpet Cleaning, Window Cleaning & Power Washing, Turnover Cleaning. Se quitaron Disinfection y Floor Care, que venían del sitio viejo.
- Del FAQ: entrenamiento WHMIS y en sitio, supervisores de área con portafolio y visitas, auditorías con fotos y puntajes, cronograma por puesto, verificación de antecedentes, cobertura por enfermedad y vacaciones.
- Fotos nuevas (Unsplash, placeholder): sector-medical.jpg y sector-retail.jpg. sector-apartments.jpg reutiliza la fachada de apartamentos.

## Contenido tomado del sitio actual (omegasuperiormaintenance.com)
- Janitorial: lista de tareas, servicio de día/noche, zonas de alto contacto, insumos, productos green, sectores (law firms, financial institutions, food-grade, manufacturing).
- Certificaciones de seguridad: Avetta, ComplyWorks, BROWZ, ISN, Contractor Check, Global Risk Management Solutions. Además: fully insured & bonded.
- Superintendent: las 6 funciones, la inspección inicial y el concepto de "eyes and ears".
- Carpet & Floor: extracción con agua caliente, encapsulado, espuma seca, cada 3–4 meses, técnicos IICRC, pisos duros (strip/refinish/seal/polish).
- Windows: low-rise y high-rise, lavado a presión de garajes con agua caliente. Maintenance: pintura interior/exterior y drain flushing.
- About: day porter, housekeeping y respuesta a emergencias de inundación e incendio con Access Restoration Services (ARS).

### Del sitio actual que NO se usó (confirmar antes)
- "Since 1998" y "Ontario y Quebec" (el cuestionario dice 2014 y Ontario).
- Teléfono toll-free 1-833-763-0414 y direcciones 31 Densley Ave (Toronto), 70 Unsworth Dr (Hamilton) y 591 Colby Dr (Waterloo). Se dejó solo lo del cuestionario: 3858 Chesswood Dr y 647-427-4410.
- Ciudades Kitchener, Barrie, Windsor y Ottawa: no están en la V2.
- Servicios Emergency Cleaning y Decontamination como páginas propias, reemplazo de vidrios, garantía de pintura y "hundreds of buildings in our care".
- Equipo (Jimmy Valais, Alexander Christie): el cuestionario pide no poner bios por ahora.

## Pendientes / por validar con el cliente
- Certificaciones Avetta/ComplyWorks/BROWZ/ISN: CONFIRMADAS vigentes por el cliente (2026-11-30).
- Por confirmar: alianza con ARS y limpieza de ventanas high-rise (vienen del sitio actual).
- Relief superintendent: el FAQ dice "solo para clientes preferentes". En la web se puso "available for preferred clients"; confirmar si quieren mostrarlo.
- Shopping Centres no tiene keyword en el Excel (N/A).
- **Año de fundación**: el cuestionario dice 2014, el sitio actual dice "Since 1998". Se usó 2014.
- **Testimonios**: los 3 del slider (Mike L. de RCM, Frank de FMS y Alice de Remco) salen del sitio actual, resumidos. Confirmar el permiso.

## Animaciones (replican el IX2 de FormWise)
- Fade Up "1st/2nd": sube 1.5rem en 1s con curva inOutQuart. Los títulos entran primero y los grids 300ms después, con 120ms de escalonado entre elementos.
- Hero: palabras del H1 con máscara, la línea de la frase repartida se dibuja, la foto hace un zoom-out lento una sola vez y los contadores suben.
- Paneles Janitorial y Superintendent (igual que home1_offer de FormWise): **video de fondo** en loop, la columna en hover crece de `width:100%` a `150%` y la otra se comprime, el overlay se oscurece y se despliegan la lista y "Learn More". En móvil se apilan y el detalle se ve siempre. Los videos solo se reproducen cuando están en pantalla.
- Videos de Pexels (licencia libre), 720p sin audio: `assets/video/janitorial.mp4` (Pexels 5983927, 2.8MB) y `superintendent.mp4` (Pexels 18780266, 0.9MB). Son placeholders: lo ideal es grabar clips reales de los equipos de Omega.
- Hero con video: `assets/video/hero.mp4` (Pexels 18681561, giro lento entre torres, 16s, 1440px, 2.9MB) con poster. Alternativa local: Pexels 12361215 (CN Tower + torre de condos), pero solo dura 5s.
- Hover de columnas: ancho en 1.3s con ease-out suave. Las entradas al hacer scroll ahora duran 0.7–0.8s con curva rápida al inicio, escalonado de 80ms, y arrancan antes de entrar en pantalla.
- Contenedor igual al referente: 1428px de contenido + 24px de margen por lado (`--wrap:1476px`).
- Tabs: el fondo se desliza, la imagen entra con wipe y el texto entra escalonado. Zoom 1.05 en hover.
- Logos: marquee de 28s que se pausa en hover. Testimonios: fade automático cada 6.5s con barra de progreso, flechas y pausa en hover.
- Todo se desactiva con prefers-reduced-motion.
- **Logos de clientes y asociaciones** (lista enviada por el cliente, 2026-12-01): están en `assets/logos/`. La lista vive en `build.py` (CLIENT_GROUPS y ASSOCIATIONS) y se inserta en las páginas con los marcadores `<!--@clients-marquee-->`, `<!--@associations-->` y `<!--@clients-wall-->`.
  - Home: marquee de clientes en 2 filas (sección oscura de Industries) y la franja "Member & certified by" (ACMO · CCI · IICRC) en Qualifications.
  - About: muro de clientes por categoría (Condominium & residential 13 · Commercial 5 · Developers 3) más las asociaciones.
  - Los logos se bajaron de la web oficial de cada empresa (BGO y Simon de Wikimedia Commons) y se muestran en monocromo con CSS. Lo ideal es pedirle al cliente los archivos oficiales.
  - **Imperra**: no se encontró la empresa, así que no aparece. Confirmar el nombre exacto con el cliente.
  - "Crown": se usó Crown Realty Partners (comercial, Toronto). Existe también Crown Communities (desarrolladora residencial), que encaja con la categoría "Developers": **confirmar cuál es**.
  - DEL = Del Property Management (Tridel), ICC = ICC Property Management, MenRes = Menres Property Management, Maple Ridge = MRCM.
- **Credenciales**: ACMO, CCI, IICRC confirmadas. Seguros, WSIB, COR y similares no se mencionaron, así que no aparecen.
- **Fotos**: de Unsplash, como placeholder (el cliente no tiene fotos propias). Reemplazarlas por fotos reales de sus equipos y edificios.
- Servicio de "Disinfection" y "Floor Care" salen del sitio actual; confirmar que siguen vigentes.

## Ajustes pedidos por el cliente (2026-12-02)
- Se quitó la caja "RFP-ready vendor" del hero.
- Menú sin "Contact" (queda en el footer); el botón naranja del header y el menú móvil ahora dicen "Request a Quote" → contact.html. En el hero se mantiene "View Qualifications" como botón principal (cuestionario).
- Cifras del hero en móvil: la regla `.hero__stats span` achicaba los números animados; ahora solo aplica a las etiquetas.
- Qualifications (home) y credenciales (About) sin lenguaje RFP; el ancla #qualifications se conserva. La página Contact todavía menciona RFPs (no se pidió cambiarla).
- El cliente revisa una copia en https://markethink.ai/omega/ (Netlify, importada aparte): no se actualiza sola con el push, hay que volver a importarla.
