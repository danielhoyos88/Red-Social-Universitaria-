# Guía de Inicio Rápido

## Para Todos los Miembros del Equipo

### 1. Clonar el Repositorio
```bash
git clone <URL_DEL_REPOSITORIO>
cd RED
```

### 2. Crear tu Rama de Trabajo
```bash
# Formato: feature/tu-nombre-funcionalidad
git checkout -b feature/nombre-login
```

### 3. Configurar el Backend (Personas 1-4)

```bash
cd backend

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En macOS/Linux:
source venv/bin/activate
# En Windows:
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Copiar archivo de configuración
cp .env.example .env

# Editar .env con tus credenciales de base de datos
```

### 4. Configurar el Frontend (Personas 5-6)

```bash
cd frontend

# Instalar dependencias
npm install

# Crear archivo de configuración
echo "REACT_APP_API_URL=http://localhost:8000/api" > .env
```

### 5. Configurar Base de Datos

```bash
# Instalar PostgreSQL si no lo tienes
# macOS:
brew install postgresql

# Iniciar PostgreSQL
brew services start postgresql

# Crear base de datos
createdb red_social_db

# Ejecutar esquema
psql red_social_db < database/schema.sql
```

### 6. Ejecutar el Proyecto

**Backend**:
```bash
cd backend
python main.py
# El servidor estará en http://localhost:8000
```

**Frontend**:
```bash
cd frontend
npm start
# La aplicación estará en http://localhost:3000
```

### 7. Flujo de Trabajo Git

```bash
# 1. Asegúrate de estar en tu rama
git checkout feature/tu-funcionalidad

# 2. Hacer cambios y commits frecuentes
git add .
git commit -m "feat: descripción de tu cambio"

# 3. Subir cambios a GitHub
git push origin feature/tu-funcionalidad

# 4. Crear Pull Request en GitHub
# - Ve a GitHub
# - Crea un Pull Request de tu rama a main
# - Solicita revisión de al menos 1 compañero

# 5. Después de aprobación, hacer merge
# - El líder o tú mismo pueden hacer merge

# 6. Actualizar tu rama local
git checkout main
git pull origin main
```

### 8. Mantener tu Rama Actualizada

```bash
# Actualizar main local
git checkout main
git pull origin main

# Volver a tu rama
git checkout feature/tu-funcionalidad

# Traer cambios de main a tu rama
git merge main

# Resolver conflictos si los hay
# Después de resolver:
git add .
git commit -m "merge: actualizar con main"
git push origin feature/tu-funcionalidad
```

## Recursos Útiles

### Documentación
- FastAPI: https://fastapi.tiangolo.com/
- React: https://react.dev/
- SQLAlchemy: https://docs.sqlalchemy.org/
- Socket.IO: https://socket.io/docs/

### Testing
```bash
# Backend
cd backend
pytest

# Frontend
cd frontend
npm test
```

### Comandos Útiles

**Ver estado de Git**:
```bash
git status
git log --oneline
```

**Ver ramas**:
```bash
git branch -a
```

**Deshacer cambios**:
```bash
# Deshacer cambios no commiteados
git checkout -- archivo.py

# Deshacer último commit (mantener cambios)
git reset --soft HEAD~1
```

## Contacto y Ayuda

Si tienes problemas:
1. Revisa la documentación en `/docs`
2. Pregunta en el grupo del equipo
3. Crea un issue en GitHub con el tag "help wanted"

## Checklist Antes de Hacer Pull Request

- [ ] El código funciona sin errores
- [ ] Seguiste las convenciones de código
- [ ] Agregaste comentarios donde es necesario
- [ ] Actualizaste la documentación si es necesario
- [ ] Tu rama está actualizada con main
- [ ] El commit message es descriptivo
