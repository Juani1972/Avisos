# Avisos

Mensajes emergentes de las apps de Juan Orozco González (Android y Windows).

Las apps descargan al arrancar este archivo:

```
https://raw.githubusercontent.com/Juani1972/Avisos/main/avisos.json
```

Para cambiar los mensajes basta con editar `avisos.json` aquí, en GitHub, y
guardar (*Commit changes*). No hay que volver a compilar ninguna app. GitHub
puede tardar unos 5 minutos en servir la versión nueva.

Si no hay internet, cada app usa la última copia que descargó. Si el archivo
tiene un error, la app lo ignora y sigue con la copia anterior: por eso hay una
comprobación automática (pestaña **Actions**) que se pone en rojo si el JSON no
es válido.

## Formato de un aviso

```json
{
  "id": "navidad-2026",
  "apps": ["todas"],
  "plataformas": ["android", "windows"],
  "desde": "2026-12-15",
  "hasta": "2027-01-07",
  "primerInicio": 2,
  "cada": 3,
  "max": 2,
  "botones": ["valorar", "compartir"],
  "ayudaMenu": false,
  "enlace": "",
  "texto": {
    "es": { "titulo": "¡Felices fiestas!", "cuerpo": "Gracias por usar mis apps." },
    "en": { "titulo": "Happy holidays!", "cuerpo": "Thanks for using my apps." }
  }
}
```

| Campo | Qué hace |
|---|---|
| `id` | Nombre del aviso (puede repetirse solo en apps distintas). Si el usuario pulsa «No mostrar más», ese `id` no vuelve a salir. **Para que un aviso vuelva a salir a todos, cámbiale el `id`.** |
| `apps` | `["todas"]` o una lista: `pliegopdf`, `cook`, `teleo`, `lincescan`, `hermeo`, `warrantyvault`, `tecla`, `taller`, `misalud`… |
| `plataformas` | `android`, `windows` o las dos. Si falta, sale en las dos. |
| `desde` / `hasta` | Fechas `AAAA-MM-DD` (incluidas). Vacío = sin límite. |
| `primerInicio` | En qué arranque de la app sale la primera vez. |
| `cada` | Cada cuántos arranques vuelve a salir (0 = solo una vez). |
| `max` | Cuántas veces como máximo (0 = sin límite). |
| `botones` | Cualquiera de: `otras_apps` (tus apps en la tienda), `compartir`, `valorar` (la ficha de la app para dejar reseña), `enlace`. |
| `ayudaMenu` | `true` muestra la nota que explica dónde están «Ver nuestras apps» y «Compartir» dentro de la app. |
| `enlace` | Dirección web para el botón `enlace`. Su texto va en `texto.<idioma>.boton`. |
| `texto` | Un bloque por idioma: `es`, `en`, `fr`, `de`, `pt`, `ru`, `zh`, `ja`, `ko`. Si falta el idioma del usuario se usa `en`, luego `es`. |

Notas:

- Si hay varios avisos que tocan a la vez, sale el primero de la lista.
- En cuanto una app ha descargado este archivo, **solo** muestra los avisos de
  aquí: para quitar un aviso de una app, bórralo de la lista.
- Las comillas `"` dentro de un texto se escriben `\"`, y un salto de línea `\n`.
