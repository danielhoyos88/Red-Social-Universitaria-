# Asignación de Tareas - Red Social Universitaria

## 👤 PERSONA 1 - Líder de Proyecto & Backend Core
**Responsabilidad**: Sistema de autenticación y gestión de usuarios

### Tareas Específicas:
1. **Autenticación (auth.py)**
   - [ ] Implementar registro de usuarios con validación
   - [ ] Sistema de login con JWT
   - [ ] Generación y validación de tokens
   - [ ] Refresh tokens
   - [ ] Hash de contraseñas con bcrypt

2. **Gestión de Usuarios (users.py)**
   - [ ] Endpoint para obtener perfil de usuario
   - [ ] Endpoint para actualizar perfil
   - [ ] Subida de foto de perfil
   - [ ] Gestión de intereses y hobbies
   - [ ] Validación de datos de perfil

3. **Coordinación**
   - [ ] Revisar pull requests del equipo
   - [ ] Mantener documentación actualizada
   - [ ] Resolver conflictos de merge

**Archivos asignados**:
- `backend/app/routes/auth.py`
- `backend/app/routes/users.py`
- `backend/app/models/user.py`
- `backend/app/utils/security.py` (crear)

---

## 👤 PERSONA 2 - Especialista en IA & Matching
**Responsabilidad**: Sistema de recomendación y algoritmos de compatibilidad

### Tareas Específicas:
1. **Motor de IA (ai/engine.py)**
   - [ ] Implementar vectorización de intereses
   - [ ] Algoritmo de similitud coseno
   - [ ] Modelo de predicción de compatibilidad
   - [ ] Análisis de patrones de comunicación
   - [ ] Sistema de scoring

2. **Servicio de Matching (matching_service.py)**
   - [ ] Algoritmo de recomendación de usuarios
   - [ ] Cálculo de score de compatibilidad
   - [ ] Filtros de búsqueda (universidad, carrera, etc.)
   - [ ] Sistema de ranking de sugerencias

3. **Entrenamiento de Modelos**
   - [ ] Crear dataset de prueba
   - [ ] Entrenar modelo de compatibilidad
   - [ ] Validar precisión del modelo

**Archivos asignados**:
- `backend/app/ai/engine.py`
- `backend/app/ai/models.py` (crear)
- `backend/app/services/matching_service.py`
- `backend/app/routes/matching.py` (crear)

---

## 👤 PERSONA 3 - Backend Developer (Interacciones)
**Responsabilidad**: Sistema de likes, matches y calificaciones

### Tareas Específicas:
1. **Interacciones (interactions.py)**
   - [ ] Endpoint para dar like
   - [ ] Endpoint para pasar (skip)
   - [ ] Detección de match mutuo
   - [ ] Obtener lista de matches
   - [ ] Historial de interacciones

2. **Sistema de Calificación**
   - [ ] Calificación de interacción post-chat
   - [ ] Almacenamiento de ratings
   - [ ] Estadísticas de calidad de matches

3. **Lógica de Negocio**
   - [ ] Validar que no haya interacciones duplicadas
   - [ ] Notificar cuando hay match
   - [ ] Gestionar estado de matches (activo/inactivo)

**Archivos asignados**:
- `backend/app/routes/interactions.py`
- `backend/app/models/interaction.py`
- `backend/app/services/interaction_service.py` (crear)

---

## 👤 PERSONA 4 - Backend Developer (Chat & Tiempo Real)
**Responsabilidad**: Sistema de mensajería y WebSockets

### Tareas Específicas:
1. **Mensajería (messages.py)**
   - [ ] Endpoint para enviar mensaje
   - [ ] Endpoint para obtener mensajes de un match
   - [ ] Marcar mensajes como leídos
   - [ ] Paginación de mensajes

2. **WebSocket**
   - [ ] Implementar conexión WebSocket
   - [ ] Broadcast de mensajes en tiempo real
   - [ ] Gestión de usuarios conectados
   - [ ] Indicador de "escribiendo..."

3. **Notificaciones**
   - [ ] Sistema de notificaciones push
   - [ ] Notificar nuevos matches
   - [ ] Notificar nuevos mensajes

**Archivos asignados**:
- `backend/app/routes/messages.py`
- `backend/app/models/message.py`
- `backend/app/services/websocket_service.py` (crear)
- `backend/app/services/notification_service.py` (crear)

---

## 👤 PERSONA 5 - Frontend Lead
**Responsabilidad**: Arquitectura frontend, autenticación y perfiles

### Tareas Específicas:
1. **Autenticación UI**
   - [ ] Página de Login completa
   - [ ] Página de Registro completa
   - [ ] Validación de formularios
   - [ ] Manejo de errores
   - [ ] Redirecciones

2. **Perfiles**
   - [ ] Página de perfil de usuario
   - [ ] Formulario de edición de perfil
   - [ ] Subida de foto de perfil
   - [ ] Gestión de intereses (tags)
   - [ ] Vista de perfil de otros usuarios

3. **Arquitectura**
   - [ ] Configurar Context API o Redux
   - [ ] Sistema de rutas protegidas
   - [ ] Manejo global de autenticación
   - [ ] Componentes reutilizables

**Archivos asignados**:
- `frontend/src/pages/Login.js`
- `frontend/src/pages/Register.js`
- `frontend/src/pages/Profile.js`
- `frontend/src/components/Auth/` (crear componentes)
- `frontend/src/components/Profile/` (crear componentes)
- `frontend/src/context/AuthContext.js` (crear)

---

## 👤 PERSONA 6 - Frontend Developer (Matching & Chat)
**Responsabilidad**: Interfaz de matching y chat

### Tareas Específicas:
1. **Matching UI**
   - [ ] Página de matching (tipo Tinder)
   - [ ] Sistema de swipe (like/pass)
   - [ ] Animaciones de transición
   - [ ] Mostrar score de compatibilidad
   - [ ] Lista de matches

2. **Chat UI**
   - [ ] Página de chat
   - [ ] Lista de conversaciones
   - [ ] Interfaz de mensajes
   - [ ] Integración con WebSocket
   - [ ] Indicador de mensajes no leídos
   - [ ] Indicador de "escribiendo..."

3. **Componentes Interactivos**
   - [ ] Tarjetas de usuario
   - [ ] Burbujas de mensaje
   - [ ] Notificaciones toast

**Archivos asignados**:
- `frontend/src/pages/Matching.js`
- `frontend/src/pages/Chat.js`
- `frontend/src/components/Matching/` (crear componentes)
- `frontend/src/components/Chat/` (crear componentes)
- `frontend/src/services/websocket.js` (crear)

---

## Cronograma Sugerido

### Semana 1: Setup y Fundamentos
- Persona 1: Autenticación básica
- Persona 2: Estructura del motor de IA
- Persona 3: Modelos de interacciones
- Persona 4: Estructura de mensajería
- Persona 5: Login y Registro UI
- Persona 6: Estructura de componentes

### Semana 2: Funcionalidades Core
- Persona 1: Gestión de perfiles
- Persona 2: Algoritmo de matching
- Persona 3: Sistema de likes/matches
- Persona 4: WebSocket básico
- Persona 5: Perfiles UI
- Persona 6: Matching UI

### Semana 3: Integración
- Persona 1: Testing de autenticación
- Persona 2: Optimización de IA
- Persona 3: Sistema de calificación
- Persona 4: Chat en tiempo real
- Persona 5: Integración con backend
- Persona 6: Chat UI completo

### Semana 4: Testing y Refinamiento
- Todo el equipo: Testing integrado
- Todo el equipo: Corrección de bugs
- Todo el equipo: Documentación
- Todo el equipo: Preparación de demo

---

## Convenciones de Commits

```
feat: Nueva funcionalidad
fix: Corrección de bug
docs: Documentación
style: Formato de código
refactor: Refactorización
test: Tests
chore: Tareas de mantenimiento
```

**Ejemplos**:
- `feat(auth): implementar registro de usuarios`
- `fix(matching): corregir algoritmo de compatibilidad`
- `docs(readme): actualizar instrucciones de instalación`

---

## Comunicación del Equipo

1. **Daily Standup** (opcional): 15 min diarios
   - ¿Qué hice ayer?
   - ¿Qué haré hoy?
   - ¿Tengo algún bloqueador?

2. **Pull Requests**:
   - Descripción clara de cambios
   - Al menos 1 revisión antes de merge
   - Pasar tests antes de merge

3. **Issues en GitHub**:
   - Crear issues para bugs y features
   - Asignar responsables
   - Usar labels (bug, enhancement, etc.)
