# Agents Configuration — Pieza (Sandra & Damián)

Este proyecto usa **opencode agents** para asistir la creación de una pieza híbrida (danza contemporánea/clásico + clown + bufón + videoarte) para dos intérpretes.

## Nota conceptual

El **Bufón** es solo un aspecto del trabajo, no el nombre de la pieza (que aún no tiene título). Las referencias en `sesiones/Referencias.md` alimentan ideas y propuestas del agent.

## Formato de respuesta en Discord

- Cuando la respuesta sea **larga** (resúmenes, listados, documentos), estructurarla como un **mensaje embed de Discord**: título, secciones con encabezados, bloques de cita, listas y emoji, en lugar de texto plano corrido.
- Para respuestas **cortas**, mantener el estilo simple: pocas líneas, sin exceso de formato.

## Organización de Carpetas

El proyecto se organiza en dos carpetas principales:

- **`sesiones/`** — Registros de cada sesión de ensayo realizada, plantillas base, referencias y material de composición.
- **`ideas/`** — Ideas, cuadros, guiones y propuestas de material (no necesariamente vinculadas a una sesión concreta).
- **`personajes/`** — Fichas y plantillas de personajes de la pieza.

## Agent Principal

**`director-bufon`** — Director/Dramaturg virtual
- Ubicación: `.opencode/agent/director-bufon.md`
- Rol: Planificación de sesiones, análisis de material, estructuración dramática, integración video, documentación
- Modo: `primary`

### Cómo invocarlo
Desde opencode en este directorio:
```bash
opencode -a director-bufon
```
O dentro de una sesión: menciona `@director-bufon` o pide "cambia al agent director-bufon".

---

## Flujo de Trabajo con el Agent

### Inicio de sesión de ensayo
1. Abre opencode en `/root/.kimaki/projects/kimaki/datos/danza`
2. Activa `director-bufon`
3. El agent leerá: `sesiones/`, `personajes/`, última `Sesion_XX.md`, `AGENTS.md`, carpeta `video_bruto/`
4. Te propondrá foco y ajustes para la sesión de hoy

### Durante el ensayo
- Puedes consultar al agent entre ejercicios: "¿Esto va hacia la pieza o es solo ejercicio?"
- El agent sugiere variaciones, cruces, objetos, dinámicas Sandra/Damián

### Fin de sesión
- El agent ayuda a redactar `Sesion_XX.md` (registro + hallazgos + pregunta next) en `sesiones/`
- Actualiza `Vocabulario_Bufon.md` y `Estructura_Pieza.md` si hay avances

---

## Archivos de Referencia del Proyecto

| Archivo | Carpeta | Propósito | Actualización |
|---------|---------|-----------|---------------|
| `_plantilla-sesion.md` | `sesiones/` | Plantilla base sesión experimentación | Rara vez |
| `Sesion_XX.md` | `sesiones/` | Registro de cada sesión realizada | Cada sesión |
| `Referencias.md` | `sesiones/` | Técnicas, influencias y referencias (Body Weather, Andrés Corchero, Leo Bassi, Marcel Marceau, James Thierrée...) | Continuo |
| `ideas.md` | `ideas/` | Ideas generales y propuestas | Continuo |
| `guion-dinero-i.md` | `ideas/` | Guion cuadro "Dinero" | Cuando se desarrolle |
| `carmen_partes.md` | `ideas/` | Partes cuadro Carmen | Cuando se desarrolle |
| `ficha-plantilla.md` | `personajes/` | Plantilla para fichas de personaje | Rara vez |
| `ficha-<nombre>.md` | `personajes/` | Ficha individual de personaje | Continuo |
| `video_bruto/` | raíz | Grabaciones crudas (Damián graba) | Cada sesión |
| `video_edit/` | raíz | Ediciones, loops, mapping tests | Fase composición |

---

## Fases del Proyecto

1. **Experimentación** (Sesiones 1-6): Vocabulario, dinámica dúo, descubrimiento bufón
2. **Composición** (Sesiones 7-12): Secuencias fijas, duetos, números, video editado
3. **Montaje** (Sesiones 13-18): Arco completo, ritmo global, video integrado live
4. **Funciones**: Versión definitiva, rider, dossier, adaptación

---

## Próxima Acción

> **Sesión 1**: Experimentación pura. Usar `sesiones/_plantilla-sesion.md` como guía.
> - Sandra: traer 2-3 frases movimiento base
> - Damián: setup grabación (celular + trípode + luz)
> - Objetos: 3-4 cada uno (bastón, libro, espejo, flor, silla, foco...)
> - Objetivo: hallar "motor" del bufón de cada uno + primera dinámica dúo
## Conversión Markdown a PDF

Para convertir un archivo Markdown a PDF de forma local y eficiente (sin tokens de IA), usa:

```bash
/home/assistant/data/danza/md2pdf.py <input.md> <output.pdf> [style.css]
```

El tercer argumento (opcional) permite pasar un archivo CSS para personalizar el estilo. El script usa las librerías `markdown` y `weasyprint` ya instaladas.
