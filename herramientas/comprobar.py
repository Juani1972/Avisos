"""Comprueba que avisos.json es válido y avisa de los fallos típicos."""
import json, re, sys

IDIOMAS = {"es", "en", "fr", "de", "pt", "ru", "zh", "ja", "ko"}
BOTONES = {"otras_apps", "compartir", "valorar", "enlace"}
FECHA = re.compile(r"^\d{4}-\d{2}-\d{2}$")

def main(ruta):
    try:
        datos = json.load(open(ruta, encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit(f"ERROR: el JSON no es válido (línea {e.lineno}, columna {e.colno}): {e.msg}")
    errores, apps_por_id, total = [], {}, 0
    for i, a in enumerate(datos.get("avisos", []), 1):
        total += 1
        donde = f"aviso {i} ({a.get('id', 'sin id')})"
        apps = {str(x).lower() for x in a.get("apps", [])}
        if not a.get("id"): errores.append(f"{donde}: falta el id")
        else:
            # El mismo id vale para apps distintas (cada app guarda lo suyo),
            # pero no dos veces para la misma app.
            previas = apps_por_id.setdefault(a["id"], set())
            if previas & apps or (previas and "todas" in apps) or "todas" in previas:
                errores.append(f"{donde}: id repetido para la misma app")
            previas |= apps
        if not a.get("apps"): errores.append(f"{donde}: falta 'apps'")
        for campo in ("desde", "hasta"):
            v = a.get(campo, "")
            if v and not FECHA.match(v): errores.append(f"{donde}: '{campo}' debe ser AAAA-MM-DD")
        for b in a.get("botones", []):
            if b not in BOTONES: errores.append(f"{donde}: botón desconocido '{b}'")
        if "enlace" in a.get("botones", []) and not a.get("enlace"):
            errores.append(f"{donde}: tiene botón 'enlace' pero no 'enlace'")
        texto = a.get("texto", {})
        if not texto: errores.append(f"{donde}: no tiene textos")
        for l, t in texto.items():
            if l not in IDIOMAS: errores.append(f"{donde}: idioma desconocido '{l}'")
            if not t.get("titulo") and not t.get("cuerpo"): errores.append(f"{donde}: texto '{l}' vacío")
        faltan = IDIOMAS - texto.keys()
        if faltan: print(f"Nota: {donde} no tiene {', '.join(sorted(faltan))} (se usará inglés o español)")
    if errores:
        sys.exit("ERRORES:\n- " + "\n- ".join(errores))
    print(f"OK: {total} aviso(s)")

main(sys.argv[1] if len(sys.argv) > 1 else "avisos.json")
