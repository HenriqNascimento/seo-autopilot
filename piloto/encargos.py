"""Encargos puntuales del dueño del sitio (estado/encargos.json). Cada uno se ejecuta una vez y queda registrado.

Tipos:
  pagina_seo      cambia <title> y meta description de una página del sitio (HubSpot)
  actualizar_post reescribe un post existente con unas instrucciones (p. ej. ponerlo al día de año)
  ampliar_post    añade secciones/FAQ que responden a sus consultas reales de GSC y mejora su snippet
  reescribir_post reescribe por completo un post existente con el proceso normal (briefing, redacción, edición y
                  control de calidad) y un título/encargo del dueño; conserva el URL y lo que ya ha ganado en Google
  limpiar_head    vacía el «head HTML» de un post que duplica title/meta/canonical del tema (guarda copia)
"""
import datetime as dt
import re
import urllib.parse

from . import gsc, hubspot, ia, redaccion
from .base import SIMULAR, guardar, http, leer, registrar, sitio
from .cms import cms

SNIPPET = {"type": "object", "required": ["titulo_seo", "meta_description"],
           "properties": {"titulo_seo": {"type": "string", "description": "45-60 caracteres"},
                          "meta_description": {"type": "string", "description": "140-155 caracteres"}}}
ACTUALIZACION = {"type": "object", "required": ["html", "titulo", "titulo_seo", "meta_description", "cambios"],
                 "properties": {"html": {"type": "string", "description": "cuerpo completo del post en HTML"},
                                "titulo": {"type": "string"}, "titulo_seo": {"type": "string"},
                                "meta_description": {"type": "string"}, "cambios": {"type": "string"}}}


def _url(u):
    return urllib.parse.unquote(u).rstrip("/").lower()


def _post(url):
    for p in cms().posts_publicados(leer("config.json", {}).get("blog_id")):
        if _url(p["url"]) == _url(url):
            return p
    raise RuntimeError(f"no encuentro el post {url} en el blog")


def _revisar(texto, titulo_seo, meta):
    bajo = re.sub(r"<[^>]+>", " ", texto).lower()
    fallos = [f"expresión prohibida «{p}»" for p in redaccion.PROHIBIDAS if p in bajo]
    if titulo_seo and len(titulo_seo) > 65:
        fallos.append(f"título SEO de {len(titulo_seo)} caracteres")
    if meta and not 120 <= len(meta) <= 160:
        fallos.append(f"meta description de {len(meta)} caracteres")
    return fallos


def pagina_seo(e):
    h = hubspot._h()
    for tipo in ("site-pages", "landing-pages"):
        pags = http("GET", f"{hubspot.API}/cms/v3/pages/{tipo}?limit=100", cabeceras=h).get("results", [])
        pag = next((p for p in pags if _url(p.get("url", "")) == _url(e["url"])), None)
        if pag:
            break
    else:
        raise RuntimeError(f"no encuentro la página {e['url']} en HubSpot")
    fallos = _revisar("", e["titulo_seo"], e["meta"])
    if fallos:
        raise RuntimeError("; ".join(fallos))
    if not SIMULAR:
        base = f"{hubspot.API}/cms/v3/pages/{tipo}/{pag['id']}"
        http("PATCH", base + "/draft", {"htmlTitle": e["titulo_seo"], "metaDescription": e["meta"]}, h)
        http("POST", base + "/draft/push-live", {}, h)
    return f"«{pag.get('htmlTitle')}» → «{e['titulo_seo']}»"


def actualizar_post(e):
    p = _post(e["url"])
    actual = cms().obtener(p["id"])
    cuerpo = actual["postBody"]
    r = ia.tarea(redaccion._system(), f"""Actualiza este artículo ya publicado. Encargo: {e['instrucciones']}

Reglas: conserva la estructura, el tono, todos los enlaces y todo lo que siga siendo correcto. No acortes. Verifica con búsqueda web cualquier dato que cambies o añadas. Nada de precios, estudios, porcentajes ni casos inventados. Devuelve el cuerpo HTML COMPLETO (mismas etiquetas que el original), el H1, el título SEO (45-60 caracteres), la meta description (140-155) y un resumen de los cambios.

H1 actual: {actual.get('name')}
Título SEO actual: {actual.get('htmlTitle')}
Meta actual: {actual.get('metaDescription')}
Cuerpo actual (HTML): {cuerpo}""", ACTUALIZACION, web=True, pensar="high", max_tokens=60000)
    if e.get("titulo_seo"):  # el dueño fija el <title>
        r["titulo_seo"] = e["titulo_seo"]
    viejo, nuevo = len(re.sub(r"<[^>]+>", " ", cuerpo).split()), len(re.sub(r"<[^>]+>", " ", r["html"]).split())
    fallos = _revisar(r["html"], r["titulo_seo"], r["meta_description"])
    if nuevo < 0.9 * viejo:
        fallos.append(f"el texto se ha acortado ({viejo} → {nuevo} palabras)")
    enlaces = set(re.findall(r'href="([^"]+)"', cuerpo)) - set(re.findall(r'href="([^"]+)"', r["html"]))
    if enlaces:
        fallos.append(f"se han perdido enlaces: {sorted(enlaces)[:3]}")
    ob = sitio().get("enlace_obligatorio")
    if e.get("con_enlace_obligatorio") and ob and ob["url"] not in r["html"]:
        fallos.append(f"falta el enlace interno a {ob['url']}")
    for obligatorio in e.get("debe_contener", []):
        if obligatorio.lower() not in (r["titulo"] + r["titulo_seo"]).lower():
            fallos.append(f"el título no contiene «{obligatorio}»")
    if fallos:
        raise RuntimeError("actualización rechazada: " + "; ".join(fallos))
    if not SIMULAR:
        cms().actualizar_en_vivo(p["id"], {"postBody": r["html"], "name": r["titulo"], "htmlTitle": r["titulo_seo"],
                                           "metaDescription": r["meta_description"]})
    return f"{viejo} → {nuevo} palabras; {r['titulo_seo']}; {r['cambios'][:300]}"


def ampliar_post(e):
    from . import aprendizaje
    p = _post(e["url"])
    m = next((f for f in gsc.consulta(["page"], dias=56, limite=500) if _url(f["page"]) == _url(p["url"])),
             {"posicion": 0, "impresiones": 0})
    consultas = gsc.consultas_de_pagina(p["url"], dias=56, limite=25)
    sn = ia.tarea(redaccion._system(), f"""Este artículo («{p['name']}», título SEO actual «{p.get('htmlTitle')}») sale en la posición {m['posicion']:.1f} con {m['impresiones']} impresiones y casi ningún clic. Consultas reales: {[(q['query'], q['impresiones']) for q in consultas]}
Escribe un título SEO (45-60 caracteres, con la consulta principal al principio, sin marca) y una meta description (140-155 caracteres) que respondan a esas búsquedas y den motivo para hacer clic a un dentista. Sin promesas de plazos, precios ni garantías.""", SNIPPET)
    fallos = _revisar("", sn["titulo_seo"], sn["meta_description"])
    if fallos:
        raise RuntimeError("snippet rechazado: " + "; ".join(fallos))
    r = aprendizaje.ampliar({"slug": p["slug"], "url": p["url"], "keyword": e["keyword"], "post_id": p["id"]},
                            m["posicion"], m["impresiones"],
                            {"htmlTitle": sn["titulo_seo"], "metaDescription": sn["meta_description"]})
    return f"{sn['titulo_seo']} | {r['resumen_cambios'][:300]}"


def limpiar_head(e):
    p = _post(e["url"])
    head = cms().obtener(p["id"]).get("headHtml") or ""
    if not re.search(r"<title|rel=\"canonical\"|application/ld\+json", head):
        return f"sin cambios: el head HTML no tiene title/canonical/JSON-LD ({len(head)} caracteres)"
    guardar(f"copias/head-{p['slug'].replace('/', '_')}.html", head)
    if not SIMULAR:
        cms().actualizar_en_vivo(p["id"], {"headHtml": ""})
    return f"head HTML vaciado ({len(head)} caracteres, copia en estado/copias/)"


def reescribir_post(e):
    from .publicacion import existentes
    p = _post(e["url"])
    actual = cms().obtener(p["id"])
    guardar(f"copias/cuerpo-{p['id']}.html", actual.get("postBody") or "")  # copia del texto anterior
    tema = {"slug": p["slug"], "keyword": e["keyword"], "secundarias": e.get("secundarias", []),
            "enfoque": e.get("instrucciones", ""), "instrucciones": e.get("instrucciones", ""),
            "titulo_fijo": e.get("titulo"), "titulo_seo_fijo": e.get("titulo_seo")}
    otros = [x for x in existentes() if _url(x["url"]) != _url(p["url"])]
    a, nota, _ = redaccion.escribir(tema, otros)
    cuerpo = redaccion.a_html(a, sitio()["url"])
    if not SIMULAR:
        cms().actualizar_en_vivo(p["id"], {"postBody": cuerpo, "name": a["titulo"], "htmlTitle": a["titulo_seo"],
                                           "metaDescription": a["meta_description"], "postSummary": a["resumen"]})
    guardar(f"articulos/{p['slug'].replace('/', '_')}.json", {"articulo": a, "html": cuerpo, "reescrito": True})
    return f"{redaccion.palabras(a)} palabras; nota mínima {min(nota.values())}; {a['titulo_seo']}"


def pendientes():
    return [e for e in leer("encargos.json", []) if e.get("estado", "pendiente") == "pendiente"]


def ejecutar():
    """Ejecuta los encargos pendientes; uno que falla queda con su motivo y no frena a los demás."""
    todos = leer("encargos.json", [])
    fallos = 0
    for e in todos:
        if e.get("estado", "pendiente") != "pendiente":
            continue
        try:
            res = {"pagina_seo": pagina_seo, "actualizar_post": actualizar_post, "ampliar_post": ampliar_post,
                   "limpiar_head": limpiar_head, "reescribir_post": reescribir_post}[e["tipo"]](e)
            e.update(estado="hecho", fecha=dt.date.today().isoformat(), resultado=res)
            registrar("encargo", tipo=e["tipo"], url=e["url"], resultado=res[:300])
            print(f"✅ {e['tipo']} {e['url']}: {res}")
        except Exception as x:
            fallos += 1
            e["intentos"] = e.get("intentos", 0) + 1
            e["ultimo_error"] = str(x)[:500]
            if e["intentos"] >= 3:
                e["estado"] = "fallido"
            registrar("error", tipo="encargo", url=e["url"], motivo=str(x)[:300])
            print(f"❌ {e['tipo']} {e['url']}: {x}")
        guardar("encargos.json", todos)
    if fallos:
        raise RuntimeError(f"{fallos} encargo(s) fallaron (se reintentan en la próxima ejecución, máx. 3)")
