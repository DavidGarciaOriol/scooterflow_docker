# Estructura del Proyecto

- scooterflow/
    - app/
        - main.py
        - models.py
        - esquemas.py
        - crud.py
        - database.py
    - tests/
        - test_api.py
    - migrations/
    - Dockerfile
    - docker-compose.yml
    - requirements.txt
    - pytest.ini

# Levantar Proyecto
Desde la raíz del repositorio, ejecutar:
`
docker compose up --build
`

La API estará disponible en: 
http://localhost:8000

Documentación y CRUD:
http://localhost:8000/docs

# Aplicar Migraciones
Para aplicar las migraciones, ejecutamso el siguiente comando:
`
docker compose exec api alembic upgrade head
`

# Ejecución de Tests Manual
Para ejecutar la batería de tests con pytest:
`
docker compose exec api pytest
`

# Integración Continua
El proyecto incluye un workflow de GitHub Actions:

1. Levanta una base de datos PostgreSQL

2. Instala las dependencias

3. Ejecuta las migraciones

4. Ejecuta los tests automáticamente en cada push a main.