---
name: actualiza-repo
description: Cuando el usuario diga "actualiza repositorio" o similar, sincronizar el vault con GitHub: pull, commit de cambios y push.
---

# Skill: Actualizar repositorio

Cuando el usuario pida "actualiza repositorio", "sync repo", "sube cambios" o equivalente:

1. Ejecutar `bash /root/companies/damian/data/danza/scripts/sync.sh` (pull + commit si hay cambios + push).
2. Mostrar el resultado (git status / último commit).
3. Si falla la autenticación, avisar y sugerir configurar token.

No modificar archivos de contenido; solo sincronizar.
