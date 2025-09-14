# Copilot Instructions for Lobos_DDD

## Arquitectura General

- El proyecto sigue una arquitectura DDD (Domain-Driven Design) tanto en el backend (`backend/game/`) como en el frontend (`frontend/src/`).
- **Backend**: Separado en `domain` (entidades, repositorios, value objects), `application` (servicios, casos de uso), `infrastructure` (persistencia, sockets) y `presentation` (eventos, rutas).
- **Frontend**: Estructura similar, con `domain`, `application`, `infrastructure` y `presentation` bajo `src/`.
- La comunicación entre frontend y backend probablemente se realiza vía WebSockets (ver `socket_manager.py`) y/o HTTP (ver `routes.py`).

## Flujos de trabajo clave

- **Backend**:
  - Ejecuta el backend desde `backend/app.py`.
  - Las dependencias están en `backend/requirements.txt`.
  - Los servicios y casos de uso se definen en `game/application/`.
  - La persistencia y gestión de sockets está en `game/infrastructure/`.
- **Frontend**:
  - Usa React + TypeScript + Vite (`frontend/`).
  - Ejecuta el frontend con `npm run dev` desde `frontend/`.
  - Configuración de ESLint y TypeScript en `frontend/`.

## Convenciones y patrones

- **DDD**: Mantén la separación estricta entre capas (domain, application, infrastructure, presentation).
- **Value Objects** y **Entities**: Define lógica de dominio en `entities.py`/`entities.ts` y `value_objects.py`/`valueObjects.ts`.
- **Servicios**: Implementa lógica de aplicación en `services.py`/`services.ts`.
- **Adaptadores**: Usa `infrastructure/adapters.ts` para integración con APIs externas o almacenamiento.
- **Eventos y rutas**: Gestiona eventos y endpoints en `presentation/events.py` y `routes.py`.

## Ejemplos de archivos clave

- Backend: `backend/game/domain/entities.py`, `backend/game/application/services.py`, `backend/game/infrastructure/socket_manager.py`
- Frontend: `frontend/src/domain/entities.ts`, `frontend/src/application/services.ts`, `frontend/src/infrastructure/adapters.ts`


## Integraciones y dependencias

- **Backend**: Python, dependencias en `backend/requirements.txt`. Utiliza **MongoDB** como base de datos principal (ver configuración en `.env` y archivos de infraestructura).
- **Frontend**: React, Vite, TypeScript, dependencias en `frontend/package.json`.
- **Comunicación**: WebSockets y HTTP.

## Control de versiones

- Se utiliza **git flow** como estrategia de ramificación. Usa ramas `feature/`, `develop`, `release/`, `hotfix/` y `main` según el flujo estándar.

## Archivos recomendados para .gitignore

- Para el backend, asegúrate de ignorar:
  - `backend/.env` (variables sensibles)
  - `__pycache__/`, `*.pyc`, `*.pyo` (archivos de caché de Python)
  - `.mypy_cache/`, `.pytest_cache/`, `.coverage` (cachés y reportes de testing)
  - Archivos temporales de IDE: `.vscode/`, `.idea/`, `.DS_Store`

- El frontend ya ignora `node_modules/`, `dist/`, logs y archivos de IDE.

## Notas adicionales

- Sigue la estructura DDD para nuevas funcionalidades.
- Mantén la coherencia de nombres y carpetas entre frontend y backend.
- Consulta los archivos mencionados para ejemplos de implementación.
- Mantén actualizado el `.gitignore` para evitar exponer datos sensibles o archivos generados automáticamente.
