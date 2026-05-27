# GastoControl

App web para registrar, organizar y visualizar gastos e ingresos mensuales.

## Stack

- Python 3.12 / Django 6.0
- PostgreSQL 16
- Tailwind CSS (CDN)
- Docker + Docker Compose

## Requisitos

- Docker
- Docker Compose

## Instalación

```bash
cp .env.example .env
docker compose up --build
```

La app estará disponible en http://localhost:8000.

## Uso

| Ruta | Descripción |
|------|-------------|
| `/register/` | Crear cuenta |
| `/login/` | Iniciar sesión |
| `/dashboard/` | Resumen mensual |
| `/transactions/` | Lista de movimientos |
| `/transactions/create/` | Nuevo movimiento |
| `/categories/` | Lista de categorías |
| `/categories/create/` | Nueva categoría |
| `/admin/` | Panel de administración |

## Variables de entorno

Ver `.env.example`:

```
DEBUG=True
SECRET_KEY=change-me
DATABASE_URL=postgres://postgres:postgres@db:5432/gasto_control
```
