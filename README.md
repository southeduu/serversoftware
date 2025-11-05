Servicio de Notas - Arquitectura Hexagonal (Python + FastAPI)
-----------------------------------------------------------
Estructura principal:
  - src/domain: entidades y puertos (interfaces)
  - src/application: use cases / commands / services (la 'application' o 'task' layer)
  - src/adapters/inbound: adaptador de entrada (FastAPI)
  - src/adapters/outbound: adaptador de salida (In-memory repository)
  - src/framework: arranque (uvicorn)

Endpoints:
  - POST /api/notes     -> Crear nota
  - GET  /api/notes     -> Listar notas
  - DELETE /api/notes/{id} -> Eliminar nota por id

Requisitos:
  pip install -r requirements.txt
  uvicorn src.framework.main:app --reload --port 8000
