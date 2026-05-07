# 🌳 Flujo de Trabajo con Ramas

## Estructura de Ramas

```
main (producción - solo código estable)
  ↑
  └── develop (desarrollo - integración del equipo)
        ↑
        ├── feature/persona1-auth
        ├── feature/persona2-ai
        ├── feature/persona3-interactions
        ├── feature/persona4-chat
        ├── feature/persona5-frontend-auth
        └── feature/persona6-frontend-matching
```

## 📝 Instrucciones para Cada Miembro

### 1. Clonar el Repositorio (Solo la primera vez)
```bash
git clone https://github.com/danielhoyos88/Red-Social-Universitaria-.git
cd Red-Social-Universitaria-
```

### 2. Crear Tu Rama de Trabajo desde `develop`
```bash
# Asegúrate de estar en develop
git checkout develop

# Actualiza develop con los últimos cambios
git pull origin develop

# Crea tu rama personal
git checkout -b feature/tu-nombre-funcionalidad
```

**Ejemplos de nombres de rama:**
- Persona 1: `feature/auth-jwt`
- Persona 2: `feature/ai-matching`
- Persona 3: `feature/interactions-likes`
- Persona 4: `feature/websocket-chat`
- Persona 5: `feature/frontend-login`
- Persona 6: `feature/frontend-matching-ui`

### 3. Trabajar en Tu Rama
```bash
# Haz cambios en tu código
# Guarda frecuentemente

git add .
git commit -m "feat: descripción de tu cambio"

# Sube tu rama a GitHub
git push origin feature/tu-nombre-funcionalidad
```

### 4. Crear Pull Request a `develop`
1. Ve a GitHub: https://github.com/danielhoyos88/Red-Social-Universitaria-
2. Verás un botón **"Compare & pull request"**
3. **IMPORTANTE**: Asegúrate que el PR sea hacia `develop`, NO hacia `main`
   - Base: `develop` ← Head: `feature/tu-rama`
4. Escribe descripción de tus cambios
5. Solicita revisión de un compañero
6. Espera aprobación (1 persona debe aprobar)
7. Haz merge

### 5. Mantener Tu Rama Actualizada
```bash
# Cada día antes de trabajar, actualiza tu rama

# Ve a develop
git checkout develop
git pull origin develop

# Vuelve a tu rama
git checkout feature/tu-nombre-funcionalidad

# Trae los cambios de develop a tu rama
git merge develop

# Si hay conflictos, resuélvelos y luego:
git add .
git commit -m "merge: actualizar con develop"
git push origin feature/tu-nombre-funcionalidad
```

## ⚠️ REGLAS IMPORTANTES

### ✅ HACER:
- Siempre crear ramas desde `develop`
- Hacer PR hacia `develop` (no hacia `main`)
- Commits frecuentes con mensajes claros
- Pedir revisión de código a compañeros
- Actualizar tu rama con `develop` regularmente

### ❌ NO HACER:
- NO trabajar directo en `main` o `develop`
- NO hacer PR directo a `main` (solo el líder hace esto)
- NO hacer merge sin aprobación
- NO subir código que no funcione

## 🔄 Flujo Completo Resumido

```bash
# 1. Actualizar develop
git checkout develop
git pull origin develop

# 2. Crear tu rama
git checkout -b feature/mi-funcionalidad

# 3. Trabajar
# ... hacer cambios ...
git add .
git commit -m "feat: mi cambio"

# 4. Subir
git push origin feature/mi-funcionalidad

# 5. Crear PR en GitHub hacia develop

# 6. Esperar aprobación y hacer merge

# 7. Repetir desde paso 1 para nueva funcionalidad
```

## 🆘 Comandos Útiles

```bash
# Ver en qué rama estás
git branch

# Ver todas las ramas (locales y remotas)
git branch -a

# Cambiar de rama
git checkout nombre-rama

# Ver estado de tus cambios
git status

# Ver historial de commits
git log --oneline

# Deshacer cambios no guardados
git checkout -- archivo.py

# Actualizar lista de ramas remotas
git fetch origin
```

## 📅 Cronograma

- **Lunes-Viernes**: Trabajar en ramas personales → PR a `develop`
- **Viernes**: Líder revisa `develop` → Merge a `main` si todo funciona
- **Fin de semana**: `main` tiene versión estable para demo/entrega

## 💡 Consejos

1. **Commits pequeños y frecuentes** - No esperes a tener todo perfecto
2. **Mensajes descriptivos** - "feat: agregar login" es mejor que "cambios"
3. **Revisa el código de otros** - Aprenderás mucho
4. **Pregunta si tienes dudas** - Mejor preguntar que romper algo
5. **Prueba tu código** - Antes de hacer PR, asegúrate que funcione

## 🎯 Responsabilidades

### Todo el Equipo:
- Trabajar en sus ramas `feature/*`
- Hacer PR a `develop`
- Revisar PRs de compañeros (1 aprobación necesaria)

### Líder (Persona 1):
- Revisar `develop` semanalmente
- Hacer merge de `develop` → `main` cuando esté estable
- Resolver conflictos mayores
