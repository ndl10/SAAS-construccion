# Backend - Dytarsa S.L.

Estructura inicial del backend con FastAPI siguiendo Clean Architecture.

## Capas

- `app/domain`: entidades y contratos de negocio (sin dependencias externas).
- `app/application`: casos de uso y orquestacion de reglas.
- `app/infrastructure`: implementaciones tecnicas (SQLAlchemy/PostgreSQL).
- `app/interfaces`: API REST, schemas y adaptadores de entrada/salida.
- `app/core`: configuracion y conexiones compartidas.

## Arranque (fase inicial)

1. Crear entorno virtual.
2. Instalar dependencias de `requirements.txt`.
3. Ejecutar:

```bash
uvicorn app.main:app --reload
```

## Estado actual

Esta fase solo incluye estructura y esqueleto base de la API.
