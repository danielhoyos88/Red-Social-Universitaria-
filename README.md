# Red Social Universitaria por Afinidad

## Descripción del Proyecto
Aplicación enfocada en la interacción entre estudiantes a partir de intereses, gustos y afinidades, priorizando la privacidad en las etapas iniciales de conexión.

## Características Principales
- Sistema de perfiles con información relevante
- Matching basado en intereses y afinidades
- Comunicación solo cuando existe interés mutuo
- Sistema de calificación de interacción con IA
- Análisis de patrones de comunicación y comportamiento
- Gestión de interacciones temporales

## Tecnologías
- **Backend**: Python (FastAPI)
- **Frontend**: JavaScript (React)
- **Base de Datos**: PostgreSQL
- **IA**: Scikit-learn, TensorFlow
- **Tiempo Real**: WebSockets

## Estructura del Proyecto
```
RED/
├── backend/          # API y lógica de negocio
├── frontend/         # Interfaz de usuario
├── database/         # Esquemas y migraciones
└── docs/            # Documentación
```

## Instalación

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### Frontend
```bash
cd frontend
npm install
npm start
```

## Equipo de Desarrollo

### Roles y Responsabilidades

**👤 Persona 1 - Líder de Proyecto & Backend Core**
- Coordinación general del proyecto
- Autenticación y autorización (JWT)
- Gestión de usuarios y perfiles
- Archivos: `backend/app/routes/auth.py`, `backend/app/routes/users.py`, `backend/app/models/user.py`

**👤 Persona 2 - Especialista en IA & Matching**
- Sistema de recomendación
- Algoritmo de compatibilidad
- Análisis de patrones
- Archivos: `backend/app/ai/`, `backend/app/services/matching_service.py`

**👤 Persona 3 - Backend Developer (Interacciones)**
- Sistema de likes/matches
- Gestión de conexiones
- Sistema de calificación
- Archivos: `backend/app/routes/interactions.py`, `backend/app/models/interaction.py`

**👤 Persona 4 - Backend Developer (Chat & Tiempo Real)**
- Sistema de mensajería
- WebSockets
- Notificaciones en tiempo real
- Archivos: `backend/app/routes/messages.py`, `backend/app/services/websocket_service.py`

**👤 Persona 5 - Frontend Lead**
- Arquitectura del frontend
- Sistema de autenticación UI
- Perfiles de usuario
- Archivos: `frontend/src/pages/`, `frontend/src/components/Auth/`, `frontend/src/components/Profile/`

**👤 Persona 6 - Frontend Developer (Matching & Chat)**
- Interfaz de matching
- Chat UI
- Componentes de interacción
- Archivos: `frontend/src/components/Matching/`, `frontend/src/components/Chat/`

## Flujo de Trabajo Git
1. Cada miembro trabaja en su rama: `git checkout -b feature/nombre-funcionalidad`
2. Commits frecuentes con mensajes descriptivos
3. Pull request para revisión antes de merge a main
4. Mantener main siempre funcional

## API Endpoints (Planificados)
- `POST /api/auth/register` - Registro de usuario
- `POST /api/auth/login` - Inicio de sesión
- `GET /api/users/profile` - Obtener perfil
- `GET /api/matching/suggestions` - Obtener sugerencias
- `POST /api/interactions/like` - Dar like
- `GET /api/messages` - Obtener mensajes
- `POST /api/messages` - Enviar mensaje

## Convenciones de Código
- Python: PEP 8
- JavaScript: ESLint + Prettier
- Commits: Conventional Commits (feat:, fix:, docs:, etc.)
