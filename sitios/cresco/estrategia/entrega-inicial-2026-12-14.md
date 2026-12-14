# Cresco — Entrega inicial de estrategia editorial (14/12/2026)

Autor: dirección editorial, SEO y GEO (piloto). Datos observados: Search Console (últimos 90 días, volcado `estado/gsc_inventario.json` del 14/12), ficheros del blog en `cresco-web/public/blog/` y búsquedas en Google del 14/12. Todo lo que no sale de ahí aparece marcado como **hipótesis**. No hay datos de Keyword Planner, Trends, Ahrefs ni Analytics: no se usa ningún volumen de búsqueda, CPC ni dificultad.

**Decisiones ya aplicadas hoy**
- La publicación automática de Cresco queda en pausa (`estado/pausa.json`) hasta que apruebes este plan. Al retomarla, se publica **1 artículo nuevo a la semana (martes)**, en lugar de 3. Las actualizaciones y los estudios se hacen aparte.
- Se ha corregido un enlace interno roto en «Qué es el GEO» (apuntaba a `/blog/como-salir-en-chatgpt`, que da 404). Para que no se repita, el control de calidad del piloto rechaza ahora los enlaces internos a URLs que no existen.
- La cola de temas se ha rehecho según el calendario de la sección 8. Los temas que no tenían puntuación pasan a «reserva».
- El ciclo semanal (domingo) guarda una foto de Search Console para la revisión continua (comando `inventario`).

---

## 1. Inventario del contenido existente

Son 17 artículos, todos publicados entre el 02/11 y el 10/12/2026: el dominio lleva **6 semanas** con blog. En 90 días el blog suma **0 clics** y 0 enlaces externos conocidos. Las impresiones llegan casi todas en las posiciones 50-95, lo normal en un dominio tan joven. Por eso **no se retira nada por falta de tráfico**.

| # | URL (/blog/…) | Cluster | Intención | Keyword principal | Palabras | Impr. 90 d | Pos. media |
|---|---|---|---|---|---|---|---|
| 1 | mantenimiento-web-que-incluye-cuanto-cuesta | Precios | comparativa | cuánto cuesta el mantenimiento de una web | 2.269 | **190** | 92 |
| 2 | por-que-mi-negocio-no-aparece-en-google-maps | SEO local | problema | por qué mi negocio no aparece en Google Maps | 1.988 | **98** | 72 |
| 3 | como-conseguir-resenas-en-google-negocio-local | SEO local | procedimiento | cómo conseguir reseñas en Google | 2.540 | 65 | 59 |
| 4 | pagina-web-para-clinica-dental | Sectores | decisión | página web para clínica dental | 2.315 | 58 | 81 |
| 5 | cuanto-cuesta-pagina-web-negocio-local | Precios | comparativa | cuánto cuesta una página web para un negocio local | 1.607 | 26 | 78 |
| 6 | pagina-web-para-peluquerias-y-centros-estetica | Sectores | decisión | página web para peluquería | 1.444 | 16 | 49 |
| 7 | web-kit-digital-no-funciona-solucion | Rediseño | problema | web del Kit Digital no funciona | 1.795 | 8 | 44 |
| 8 | mi-web-no-recibe-visitas-que-hacer | Captación / SEO local | problema | por qué mi web no tiene visitas | 1.611 | 2 | 64 |
| 9 | pagina-web-para-fisioterapeutas | Sectores | decisión | página web para fisioterapeutas | 1.253 | 2 | 56 |
| 10 | pagina-web-para-restaurantes-sin-comisiones | Sectores | decisión | página web para restaurante | 2.248 | 2 | 53 |
| 11 | pagina-web-para-veterinarios | Sectores | decisión | página web para clínica veterinaria | 1.417 | 1 | 11 |
| 12 | pagina-web-sin-permanencia | Precios | decisión | diseño web sin permanencia | 2.113 | 1 | 92 |
| 13 | que-debe-tener-la-portada-de-una-web-local | Captación | informativa | qué debe tener la página de inicio de una web | 1.369 | 1 | 2 |
| 14 | boton-whatsapp-pagina-web-negocio-local | Captación | comercial | botón de WhatsApp en la web | 2.314 | 0 | – |
| 15 | necesito-pagina-web-si-tengo-instagram | Descubrimiento | informativa | necesito página web si tengo Instagram | 1.191 | 0 | – |
| 16 | como-salir-en-chatgpt-negocio-local | GEO | procedimiento | cómo salir en ChatGPT con un negocio local | 2.169 | 0 | – |
| 17 | que-es-el-geo-como-se-mide | GEO | informativa | qué es el GEO y cómo se mide | 1.459 | 0 | – |

**Herencia del dominio.** Search Console sigue mostrando restos de la etapa anterior:
- `/artigo-pacientes-inactivos` (hoy da 404) aparecía en la posición 3,5 para «reactivación de pacientes inactivos».
- Hay consultas de otras marcas o confusiones con el nombre: «cresco helados», «fresco», «alfresco acsucyl», «rechgo», «esqueiro».
- `www.cresco.es` ya redirige con 301 a `cresco.es`; sus impresiones son residuales.
- El `alternateName` del JSON-LD, ya publicado, ayuda a separar la marca de esas coincidencias. No hace falta nada más; se vigila en la revisión semanal.

## 2. Auditoría individual

Escalas usadas: relevancia comercial (RC), originalidad (Or) y potencial de citación en IA (Cit), de 1 a 5. Las fuentes señaladas «⚠» hay que comprobarlas en el informe original antes de la próxima actualización.

| # | RC | Or | Cit | Fuentes | Problemas | Acción |
|---|---|---|---|---|---|---|
| 1 Mantenimiento | 5 | 3 | 3 | letsencrypt, Patchstack 2026, INCIBE | Es la página con más demanda real, pero en la posición 92. Las variantes que más se buscan son «precio/tarifas/coste mantenimiento web» y el título no las recoge. | **Mejorar**: título y H1 hacia «precio», tabla de tarifas con fuentes comprobables, ejemplo de cuota anual |
| 2 Google Maps | 4 | 3 | 4 | Ayuda de Google, Whitespark | Capta «por qué mi empresa no sale en Google» (pos. 71), que no es su intención. Falta «vincular la ficha con la web» (estaba en cola como artículo aparte). | **Ampliar**: absorber la vinculación con la web y dejar lo orgánico al artículo de competencia |
| 3 Reseñas | 3 | 4 | 4 | Google, BOE, BrightLocal ⚠ | Bien resuelto, con plantillas. BrightLocal es una encuesta de EE. UU.: hay que decirlo. | **Mantener**, con un ajuste menor de fuentes |
| 4 Clínica dental | 4 | 2 | 2 | Gaceta Dental 2021 ⚠, revistadeempresa | El dato demográfico es de 2021. No aporta nada propio todavía. | **Actualizar**: fuente reciente y enlace al estudio propio (S7) |
| 5 Cuánto cuesta una web | 5 | 2 | 2 | GoDaddy, Rankia | Las fuentes son de competidores y no hay dato regional. | **Actualizar** con el estudio de precios en Galicia (S11) |
| 6 Peluquerías | 3 | 3 | 3 | Stanpa vía prensa ⚠ | Hay que comprobar la cifra de 56.000 salones en el informe de Stanpa. | **Mantener** y comprobar la cifra |
| 7 Kit Digital | 5 | 3 | 3 | BOE, Red.es | Encaja muy bien con el cliente ideal. Aparece «rescate web kit digital» (pos. 68) sin respuesta. | **Ampliar**: sección de rescate y de qué pasa con el dominio al terminar |
| 8 Mi web no recibe visitas | 4 | 2 | 3 | Google, Think with Google ⚠ (antiguo) | Se solapa con el 2 y con el futuro artículo «visitas pero no clientes» (tiene un H2 de eso). | **Reorientar** a «por qué mi empresa no aparece en Google» (SEO orgánico), manteniendo la URL |
| 9 Fisioterapeutas | 3 | 2 | 2 | **ninguna** | No tiene fuentes y la parte legal no cita nada. | **Mejorar** las fuentes (normativa sanitaria y colegio) |
| 10 Restaurantes | 3 | 3 | 4 | Google, schema.org, BOE | Correcto. | **Mantener** |
| 11 Veterinarios | 3 | 2 | 2 | Prensa sectorial | Datos de mercado sin fuente primaria. | **Mantener** y comprobar fuentes |
| 12 Sin permanencia | 5 | 3 | 3 | EUR-Lex, BOE, dominios.es | Bien. Puede solaparse con «suscripción o pago único». | **Mantener**: este se queda con «contratos» y el nuevo con «coste» |
| 13 Portada | 3 | 3 | 3 | Google | Correcto; le falta enlazar con el cluster de captación. | **Mantener** y añadir enlaces |
| 14 WhatsApp | 3 | 3 | 3 | WhatsApp, IAB ⚠ | Correcto. | **Mantener** |
| 15 Instagram | 2 | 2 | 2 | Google | Poco encaje con el cliente ideal, pero sirve de puerta de entrada. | **Mantener** |
| 16 Salir en ChatGPT | 4 | 3 | 4 | OpenAI, Google, schema.org | Debe absorber «cómo decide ChatGPT qué negocio recomendar». | **Ampliar** (consolidación) |
| 17 Qué es el GEO | 4 | 4 | 4 | OpenAI, schema.org, GA4 | Enlace roto ya corregido. Lleva 4 días publicado. | **Mantener** |

Ninguno se redirige ni se retira.

## 3. Mapa de autoridad temática

| Cluster | Pilar (actual o previsto) | Cubierto | Hueco principal |
|---|---|---|---|
| 1 Rediseño web | (nuevo) cambiar de proveedor sin perder el dominio | Kit Digital | cambiar de proveedor, renovar sin perder Google, web antigua, cuánto cuesta rediseñar |
| 2 Captación | (nuevo) visitas pero no clientes | portada, WhatsApp | conversión, rentabilidad, «nadie pide presupuesto» |
| 3 SEO local | Google Maps | Maps, reseñas, (8 reorientado) | competencia por delante, medir el posicionamiento local |
| 4 IA y GEO | Qué es el GEO | GEO, salir en ChatGPT | medir la visibilidad, datos incorrectos, robots |
| 5 Precios | Cuánto cuesta una web | coste, mantenimiento, sin permanencia | Galicia, suscripción frente a pago único, preguntas y gastos ocultos, agencia SEO |
| 6 Sectores | — (página índice cuando haya 8 o más) | dental, fisio, peluquería, restaurante, veterinario | **laboratorio dental (caso Innovadental)**, alojamiento rural, despachos, construcción, industria |
| 7 Datos propios | Observatorio Digital de las Empresas de Galicia | — | todo |

Enlazado: cada artículo nuevo enlaza a su pilar y a uno o dos hermanos. Cuando se publique, se añade el enlace desde 2-3 artículos antiguos (lo hago en la revisión de cada martes).

## 4. Canibalización

1. **8 «mi web no recibe visitas» frente a 2 «Google Maps» frente a «visitas pero no clientes»**:
   - La consulta «por qué mi empresa no sale en Google» cae hoy en el 2.
   - Solución: el 8 se queda con el SEO orgánico, el 2 con el mapa y el nuevo artículo con la conversión.
2. **«Cómo decide ChatGPT qué negocio recomendar» frente a 16**: tienen la misma intención, así que se consolida en el 16 y se quita de la cola.
3. **«Página web para centros de estética» (en cola) frente a 6**: es un duplicado y se quita de la cola.
4. **«Vincular Google Business con la web» (en cola) frente a 2**: se consolida en el 2.
5. **12 «sin permanencia» frente al nuevo «suscripción o pago único»**: el riesgo está controlado separando contratos (12) de coste a 3 años (nuevo), con enlaces cruzados.

Comprobación hecha con Search Console: ninguna consulta reparte hoy impresiones entre dos URLs del blog.

## 5. Content gaps (ordenados por encaje con el cliente ideal)

- Cambiar de proveedor web y recuperar el dominio. Es la situación que más dispara la compra en el cliente objetivo.
- Visitas sin contactos, y la rentabilidad de la web.
- Precios en Galicia, gastos ocultos y preguntas antes de contratar.
- Por qué la competencia sale antes.
- Medir la visibilidad en IA (con método propio).
- Sectores con valor en Galicia: alojamiento rural, laboratorio dental, construcción, despachos.
- **Datos propios: no hay ninguno.** Es la carencia más grave para la autoridad y para que las IA nos citen.

## 6. Benchmark competitivo (búsquedas de Google, 14/12/2026)

| Intención | Quién ocupa los resultados | Qué repiten | Qué dejan sin responder (ventaja Cresco) |
|---|---|---|---|
| Cambiar de proveedor o hosting sin perder el dominio | HubSpot, DreamHost, GoDaddy, Hostinger | pasos técnicos: copia, DNS, 301 | el empresario **sin acceso** (proveedor que no responde, dominio a nombre de la agencia); checklist de accesos; caso español (dominios.es) |
| Web con visitas pero sin contactos | Seahawk, Método Viral, DreamHost, Leadsales | embudo genérico, confianza, CTA | medición real con GA4 y GTM paso a paso para una pyme; cálculo económico; sin anglicismos |
| Cuánto cuesta rediseñar una web en España | Cronoshare, GoDaddy, Appy Pie, Neolo | rangos nacionales (800-6.500 €) sin método | **nadie publica precios de Galicia con metodología**: oportunidad para el estudio 2 |
| Diseño web A Coruña (precio) | directorios: Páxinas Galegas, Sortlist, Trustlocal, proveedores.com | listados sin datos | lo mismo; además, conviene tener perfil en esos directorios (autoridad externa) |
| Medir la visibilidad en IA | Ahrefs, SE Ranking, HubSpot, Adsmurai | sus propias herramientas de pago | método gratuito y reproducible para pymes, con las limitaciones explicadas, basado en nuestra suite de medición |
| Estado digital de las pymes de Galicia | Vodafone (2022, 156 empresas gallegas, encuesta), Hostalia (nacional, 134), ONTSI/Red.es 2021 | encuestas, datos antiguos, sin observación de webs | **no existe un estudio de observación directa de webs gallegas**: es el hueco del Observatorio |

Fuentes del benchmark:
- [HubSpot: cambiar hosting](https://blog.hubspot.es/website/cambiar-hosting)
- [DreamHost: migración de dominios](https://www.dreamhost.com/blog/es/cambiar-dominio-seo/)
- [Seahawk: errores web que frenan la conversión](https://seahawkmedia.com/es/seo/los-errores-en-los-sitios-web-perjudican-las-conversiones/)
- [Método Viral: tráfico sin clientes potenciales](https://metodoviral.com/es/blog/desarrollo-de-sitios-web/tengo-trafico-pero-mi-sitio-web-no-genera-clientes-potenciales-descubre-que-podria-estar-fallando/)
- [Cronoshare: cuánto cuesta una página web](https://cronoshare.com/cuanto-cuesta/pagina-web)
- [Sortlist A Coruña](https://www.sortlist.com/i/web-design/a-coruna-es)
- [Ahrefs: medir la visibilidad en IA](https://ahrefs.com/es/blog/medir-visibilidad-ia/)
- [SE Ranking: visibilidad en ChatGPT, Gemini y Perplexity](https://seranking.com/es/blog/cómo-medir-tu-visibilidad-en-chatgpt-gemini-y-perplexity/)
- [Informe OVE 2022 Galicia](https://www.saladeprensa.vodafone.es/c/sp/statics/Informe_OVE_2022_Galicia)
- [Hostalia: radiografía web de las empresas españolas 2022-2023](https://blog.hostalia.com/wp-content/uploads/2023/05/radiografia-estado-web-empresas-espanolas-2022-2023-informe-blog-hostalia-hosting.pdf)
- [Red.es: digitalización de las pymes 2021](https://red.es/sites/redes/files/media/documents/digitalizacionpymes2021resumenejecutivo.pdf)

## 7. Oportunidades ordenadas (puntuación 0-100)

Pesos: intención comercial 25, cliente ideal 20, demanda 15, competencia 10, originalidad 10, citación en IA 10, regional 5, refuerzo de otros contenidos 5.

En la columna de demanda, **«obs.»** significa que hay impresiones en Search Console y **«hip.»** que es una hipótesis.

| Pts | Oportunidad | Tipo | Demanda | Nota |
|---|---|---|---|---|
| 81 | Cuánto cuesta una web en Galicia (con datos propios) | Estudio + artículo | hip. («crear pagina web galicia», 1 impr.) | depende del estudio 2 |
| 79 | Mejorar el artículo de mantenimiento (precio) | Actualización | **obs.** (190 impr.) | la mejor relación esfuerzo/resultado |
| 76 | Cambiar de proveedor sin perder el dominio | Nuevo | hip. | |
| 76 | Estudio: webs de las clínicas dentales de Galicia | Estudio | hip. | herramienta propia ya hecha |
| 75 | Suscripción o pago único a 3 años | Nuevo | hip. | |
| 74 | Visitas pero no clientes | Nuevo | hip. | |
| 73 | Ampliar Google Maps | Actualización | **obs.** (98 impr.) | |
| 72 | Ampliar Kit Digital (rescate) | Actualización | **obs.** («rescate web kit digital») | |
| 71 | Qué preguntar antes de contratar y gastos ocultos | Nuevo | hip. | |
| 71 | Estudio: empresas gallegas en asistentes de IA | Estudio | hip. | bloqueado: el marcador de Gemini necesita facturación |
| 69 | Competencia por delante en Google | Nuevo | **obs.** parcial («por qué mi empresa no sale en google») | |
| 69 | Renovar sin perder posicionamiento | Nuevo | hip. | |
| 66 | Web para laboratorio dental (caso Innovadental) | Nuevo | hip. | bloqueado: falta el permiso de Luis |
| 64 | Medir la rentabilidad de la web | Nuevo | hip. | |
| 64 | Web para alojamiento rural | Nuevo | hip. | |
| 62 | Cómo saber si ChatGPT recomienda tu negocio | Nuevo | hip. | |
| 58 | ChatGPT da datos incorrectos | Nuevo | hip. | |
| 52 | Robots de IA: bloquear o permitir | Nuevo | hip. | dato propio de Cloudflare |
| 44 | Cómo decide ChatGPT | — | | consolidado en el 16 |
| 40 | Datos estructurados para negocios locales | — | | reserva |
| 29 | llms.txt | — | | descartado |

## 8. Calendario de 90 días (15/12/2026 – 14/03/2027)

Los artículos nuevos los escribe el piloto los martes; las actualizaciones y los estudios los hago en sesión. Cada pieza nueva pasa el control de calidad (sección 12) antes de publicarse.

| Sem. | Fecha | Nuevo (piloto, martes) | Actualización / estudio |
|---|---|---|---|
| S1 | 15-21 dic | Cambiar de proveedor sin perder el dominio | Mantenimiento: título, tabla y fuentes |
| S2 | 22-28 dic | Visitas pero no clientes | Kit Digital: rescate y dominio |
| S3 | 29 dic-4 ene | Qué preguntar antes de contratar y gastos ocultos | Salir en ChatGPT: consolidación |
| S4 | 5-11 ene | Suscripción o pago único a 3 años | **Estudio 1: recogida de datos** (clínicas dentales) |
| S5 | 12-18 ene | Competencia por delante en Google | Google Maps: ampliación · 8 reorientado |
| S6 | 19-25 ene | Cómo saber si ChatGPT recomienda tu negocio | Estudio 1: análisis |
| S7 | 26 ene-1 feb | — | **Publicación del estudio 1** y difusión (sección 11) · actualizar el artículo de clínica dental |
| S8 | 2-8 feb | Renovar sin perder posicionamiento | **Estudio 2: recogida** (precios en Galicia) |
| S9 | 9-15 feb | Medir la rentabilidad de la web | Fuentes de fisio, peluquerías y veterinarios |
| S10 | 16-22 feb | ChatGPT da datos incorrectos | Estudio 2: análisis |
| S11 | 23 feb-1 mar | — | **Publicación del estudio 2: cuánto cuesta una web en Galicia** · actualizar el artículo 5 |
| S12 | 2-8 mar | Web para alojamiento rural (o laboratorio dental si hay permiso) | Reseñas |
| S13 | 9-14 mar | Robots de IA (con el dato propio de Cloudflare) | Revisión de los 90 días con Search Console |

Total: 11 artículos nuevos, unas 10 actualizaciones y 2 estudios. Es menos que el ritmo anterior (unos 36 artículos en 90 días), pero cada pieza tiene una justificación propia.

## 9. Artículos que actualizar (por prioridad)

1. Mantenimiento web: título y H1 con «precio», tabla de tarifas con fuentes y cuota anual de ejemplo.
2. Google Maps: vincular la ficha con la web y dejar lo orgánico al artículo de competencia.
3. Kit Digital: rescate de la web y qué pasa con el dominio y el agente.
4. Cómo salir en ChatGPT: absorber «cómo decide» y enlazar el pilar de GEO.
5. Mi web no recibe visitas: reorientar a «por qué mi empresa no aparece en Google».
6. Clínica dental: sustituir la fuente de 2021 y enlazar el estudio 1.
7. Cuánto cuesta una web: sustituir GoDaddy y Rankia por el estudio 2.
8. Fisioterapeutas: fuentes primarias.
9. Peluquerías y veterinarios: comprobar las cifras en el informe original.
10. Reseñas: indicar que la encuesta de BrightLocal es de EE. UU.

No se cambia la fecha `dateModified` sin cambios sustanciales.

## 10. Investigaciones originales: Observatorio Digital de las Empresas de Galicia

**Estudio 1: «Cómo son las webs de las clínicas dentales de Galicia» (piloto)**
- **Pregunta**: ¿cuántas clínicas dentales de Galicia tienen una web que se pueda usar en el móvil, con un contacto fácil, y técnicamente preparada para Google y la IA?
- **Universo**: clínicas dentales con ficha en Google Maps en las 7 ciudades gallegas.
- **Muestra**: unas 60, seleccionadas por búsqueda «dentista + ciudad» en Maps, con las 8-9 primeras con web por ciudad.
  - Es una **muestra de conveniencia**: se dirá así y no se presentará como representativa.
- **Variables**, todas observables y reproducibles:
  - tiene web; HTTPS; velocidad móvil (PageSpeed: LCP y CLS); teléfono clicable; WhatsApp; formulario;
  - precio visible; datos estructurados (LocalBusiness/Dentist); coincidencia de nombre, dirección y teléfono con la ficha;
  - robots.txt frente a robots de IA; año del pie; aviso legal.
- **Herramientas**:
  - el evaluador de webs de Cresco, ya hecho;
  - PageSpeed Insights;
  - comprobación manual de un 10 % de la muestra.
- **Resultados**: tablas por variable y por ciudad, 2-3 gráficos y un CSV agregado descargable **sin nombres de clínicas** (regla: no publicar nombres de clínicas).
- **Limitaciones**: muestra pequeña, sesgo de Maps y foto de una sola fecha.
- **Por qué primero**: Cresco ya trabaja en el sector dental y tiene la herramienta de recogida, y no hay estudios equivalentes.

**Estudio 2: «Cuánto cuesta una web en Galicia: precios publicados por agencias y freelancers»**
- **Muestra**: proveedores gallegos con precios públicos en su web o en directorios (Sortlist, Páxinas Galegas, Trustlocal).
- **Variables**: precio de entrada, qué incluye, mantenimiento, permanencia y si se puede ver el precio sin pedir presupuesto.
- **Limitación**: solo precios publicados, que no son los de los presupuestos reales.

**Estudios siguientes (metodología cuando toque)**:
- **Las empresas gallegas en los asistentes de IA**: conjunto fijo de preguntas por sector y ciudad, repetidas 3 veces en ChatGPT, Perplexity y Gemini. Bloqueado: Gemini necesita facturación.
- **Rendimiento móvil por sectores**.
- **Facilidad de contacto en webs corporativas de A Coruña**.
- **Presencia digital de los alojamientos rurales** (registro de turismo de Galicia como universo).

## 11. Plan de menciones externas (nada se envía sin tu autorización)

| Pieza | Destinatarios | Formato |
|---|---|---|
| Estudio 1 (dental) | medios dentales sectoriales (p. ej. Gaceta Dental); colegio profesional de odontólogos de Galicia (comprobar nombre y canal); laboratorios y proveedores dentales gallegos | nota con 3 datos clave y el CSV agregado; artículo para LinkedIn de Henrique |
| Estudio 2 (precios) | prensa económica gallega (La Voz de Galicia, sección de economía; Economía Digital Galicia); Cámara de Comercio de A Coruña; asociaciones de empresarios y autónomos | nota de prensa, propuesta de charla o artículo invitado |
| Autoridad básica | Sortlist, Páxinas Galegas, Trustlocal, Google Business Profile de Cresco | perfiles completos con el mismo nombre, dirección y teléfono (directorios con criterio, no masivos) |
| Caso Innovadental | blog de Cresco y LinkedIn | caso con métricas reales, **solo con el permiso de Luis** |

Sin compra de enlaces, sin directorios de baja calidad y sin intercambios.

## 12. Sistema de medición SEO y GEO

| Qué | Fuente | Frecuencia | Estado |
|---|---|---|---|
| Impresiones, clics, CTR y posición por URL y consulta; páginas en posiciones 4-20; consultas sin página propia; consultas repartidas entre 2 URLs | Search Console (`inventario` automático) | semanal (domingo) | ✅ activo desde hoy |
| Sitemap leído y sin errores | Search Console | semanal, con alarma a los 14 días | ✅ |
| Leads por artículo (`?origen=slug` en los CTA hacia `/diagnostico`) y leads cualificados (marcados a mano) | formularios de cresco.es / panel | semanal | ✅ el parámetro existe; falta la casilla de «cualificado» |
| Tráfico que llega desde asistentes de IA (chatgpt.com, perplexity.ai, gemini) | GA4 / panel | mensual | ⚠ falta acceso de la cuenta de servicio a GA4 |
| Rastreo de robots de IA y respuestas 403 | registros de Cloudflare (suite geo-audit) | semanal | ✅ |
| Citaciones en IA: preguntas fijas, 3 repeticiones por asistente | marcador de geo-audit | mensual | ⚠ bloqueado hasta activar la facturación de Gemini |
| Control de calidad editorial antes de publicar | rúbrica de 100 puntos de la sección 13 del brief (mínimo 85); rechazo automático por datos inventados, enlaces rotos o cifras sin fuente | cada artículo | ◐ hoy el piloto exige nota ≥ 8/10 por criterio y controles automáticos; la rúbrica de 100 puntos queda por implantar |

**Para desbloquear la medición:**
1. Dar acceso de lectura en GA4 a la cuenta de servicio del piloto.
2. Activar la facturación de Gemini.
3. Que Luis autorice el caso Innovadental.
