# Arquitectura del Sistema - Red Social Universitaria

## Visión General

Sistema de red social universitaria basado en matching por afinidad, con arquitectura de microservicios separando backend (Python/FastAPI) y frontend (JavaScript/React).

## Diagrama de Arquitectura

```
┌─────────────────────────────────────────────────────────────┐
│                         FRONTEND                             │
│                      (React + WebSocket)                     │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │  Login   │  │ Profile  │  │ Matching │  │   Chat   │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
└─────────────────────────────────────────────────────────────┘
                            │
                    HTTP/WebSocket
                            │
┌─────────────────────────────────────────────────────────────┐
│                      BACKEND API                             │
│                     (FastAPI + Python)                       │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │   Auth   │  │  Users   │  │Interact. │  │ Messages │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              AI Engine (Matching)                     │  │
│  │  - Vectorización de intereses                        │  │
│  │  - Algoritmo de compatibilidad                       │  │
│  │  - Análisis de patrones                              │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            │
                         SQL/ORM
                            │
┌─────────────────────────────────────────────────────────────┐
│                    BASE DE DATOS                             │
│                      (PostgreSQL)                            │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │  Users   │  │Interact. │  │ Matches  │  │ Messages │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## Componentes Principales

### 1. Frontend (React)
- **Responsabilidad**: Interfaz de usuario y experiencia
- **Tecnologías**: React, React Router, Axios, Socket.IO Client
- **Características**:
  - SPA (Single Page Application)
  - Comunicación REST con backend
  - WebSocket para chat en tiempo real
  - Gestión de estado con Context API

### 2. Backend API (FastAPI)
- **Responsabilidad**: Lógica de negocio y API REST
- **Tecnologías**: FastAPI, SQLAlchemy, JWT, WebSockets
- **Características**:
  - API RESTful
  - Autenticación JWT
  - Validación con Pydantic
  - Documentación automática (Swagger)

### 3. Motor de IA
- **Responsabilidad**: Matching y recomendaciones
- **Tecnologías**: Scikit-learn, NumPy, Pandas
- **Características**:
  - Algoritmo de similitud coseno
  - Vectorización de intereses
  - Sistema de scoring
  - Análisis de patrones

### 4. Base de Datos (PostgreSQL)
- **Responsabilidad**: Persistencia de datos
- **Características**:
  - Relaciones entre entidades
  - Índices para optimización
  - Soporte JSON para datos flexibles

## Flujo de Datos

### Flujo de Autenticación
```
1. Usuario → Frontend: Ingresa credenciales
2. Frontend → Backend: POST /api/auth/login
3. Backend → DB: Valida usuario
4. Backend → Frontend: Retorna JWT token
5. Frontend: Almacena token en localStorage
6. Frontend: Incluye token en headers de peticiones
```

### Flujo de Matching
```
1. Usuario → Frontend: Solicita sugerencias
2. Frontend → Backend: GET /api/matching/suggestions
3. Backend → AI Engine: Calcula compatibilidad
4. AI Engine → DB: Obtiene usuarios y sus intereses
5. AI Engine: Procesa y rankea usuarios
6. Backend → Frontend: Retorna lista ordenada
7. Usuario → Frontend: Da like/pass
8. Frontend → Backend: POST /api/interactions/like
9. Backend → DB: Registra interacción
10. Backend: Verifica si hay match mutuo
11. Backend → Frontend: Notifica si hay match
```

### Flujo de Chat en Tiempo Real
```
1. Usuario → Frontend: Abre chat
2. Frontend → Backend: Establece conexión WebSocket
3. Backend: Registra conexión activa
4. Usuario → Frontend: Escribe mensaje
5. Frontend → Backend: Envía mensaje por WebSocket
6. Backend → DB: Guarda mensaje
7. Backend → Frontend (destinatario): Envía mensaje en tiempo real
8. Frontend: Muestra mensaje instantáneamente
```

## Seguridad

### Autenticación
- JWT (JSON Web Tokens) para autenticación stateless
- Tokens con expiración de 30 minutos
- Refresh tokens para renovación

### Autorización
- Middleware de verificación de tokens
- Validación de permisos por endpoint
- Solo usuarios autenticados pueden acceder a recursos

### Privacidad
- Perfiles privados hasta que haya match
- Mensajes solo entre usuarios con match
- Hash de contraseñas con bcrypt

### Validación
- Validación de entrada con Pydantic
- Sanitización de datos
- Protección contra SQL injection (ORM)
- CORS configurado para frontend específico

## Escalabilidad

### Horizontal
- Backend stateless permite múltiples instancias
- Load balancer para distribuir tráfico
- WebSocket con Redis para sincronización entre instancias

### Vertical
- Índices en base de datos para queries rápidas
- Caché de resultados de IA
- Paginación de resultados

### Optimizaciones
- Lazy loading de imágenes
- Compresión de respuestas
- CDN para assets estáticos

## Monitoreo y Logs

- Logs estructurados en backend
- Tracking de errores
- Métricas de performance
- Análisis de uso de IA

## Despliegue

### Desarrollo
- Backend: `python main.py` (localhost:8000)
- Frontend: `npm start` (localhost:3000)
- DB: PostgreSQL local

### Producción (Sugerido)
- Backend: AWS EC2 / Heroku / Railway
- Frontend: Vercel / Netlify
- DB: AWS RDS / Heroku Postgres
- WebSocket: Redis para pub/sub
