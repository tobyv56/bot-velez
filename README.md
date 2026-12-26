# Bot Vélez | Sistema de gestión de inventario

Backend para gestionar el inventario de un comercio, desarrollado con **Python, FastAPI y PostgreSQL**.

El proyecto nació como un bot de WhatsApp que permitía consultar y modificar productos mediante comandos. A partir de esa primera versión, evolucionó hacia una API REST con arquitectura por capas, orientada a separar las responsabilidades del sistema y facilitar su mantenimiento y crecimiento.

## Funcionalidades

La versión REST está orientada a:

- Registrar y consultar productos.
- Identificar productos por código de barras o nombre.
- Gestionar precios y existencias.
- Gestionar lotes y sus fechas de vencimiento.
- Calcular el stock de un producto a partir de sus lotes.
- Validar las operaciones mediante reglas de negocio.
- Registrar un producto y su lote en una misma transacción.

## Tecnologías

| Tecnología | Uso |
| --- | --- |
| Python | Lenguaje principal |
| FastAPI | Desarrollo de la API REST |
| PostgreSQL | Persistencia de datos |
| psycopg2 | Conexión y consultas a PostgreSQL |
| pytest | Pruebas automatizadas |
| Git y GitHub | Control de versiones |
| Neon | Base de datos PostgreSQL en la nube |

La versión original del proyecto utilizaba Twilio para la integración con WhatsApp.

## Arquitectura

La separación por capas permite que la lógica de negocio no dependa directamente de la implementación de la base de datos ni de los detalles de HTTP.

```mermaid
flowchart TD
    A[Cliente] --> B[Router / API REST]
    B --> C[Service]
    C --> D[Repository]
    D --> E[(PostgreSQL)]
    C -. Transacciones .-> F[Unit of Work]
    F -. Commit / rollback .-> E
```

- **Routers:** reciben solicitudes HTTP y delegan las operaciones.
- **Services:** concentran las validaciones y reglas de negocio.
- **Repositories:** encapsulan las consultas SQL y el acceso a los datos.
- **Unit of Work:** coordina las transacciones que involucran varias operaciones.
- **Schemas:** definen los datos de entrada y salida de la API.

## Modelo de datos

Un producto puede tener múltiples lotes. Esta separación permite registrar cantidades y vencimientos distintos sin duplicar la información del producto.

```mermaid
erDiagram
    PRODUCTO ||--o{ LOTE : contiene
    PRODUCTO {
        int id PK
        string nombre
        decimal precio
        string marca
        string codigo
    }
    LOTE {
        int id PK
        int producto_id FK
        int cantidad
        date vencimiento
    }
```

El stock total de un producto se obtiene sumando las cantidades disponibles de sus lotes.

## Instalación y ejecución local

### 1. Clonar el repositorio

```bash
git clone https://github.com/tobyv56/bot-velez.git
cd bot-velez
```

### 2. Crear un entorno virtual

```bash
python3 -m venv .venv
source .venv/bin/activate
```

En Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 4. Configurar PostgreSQL

Crear una base de datos PostgreSQL local o utilizar una instancia de Neon.

Configurar las variables de entorno solicitadas por el módulo de conexión a la base de datos y preparar las tablas del proyecto antes de iniciar la aplicación. Las credenciales deben mantenerse fuera del repositorio.

### 5. Iniciar la API

Si el punto de entrada de la rama clonada es `main.py` y la instancia de FastAPI se llama `app`:

```bash
python -m uvicorn main:app --reload
```

La documentación interactiva está disponible, con la configuración predeterminada de FastAPI, en:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Pruebas

El proyecto incorpora un enfoque de pruebas automatizadas para validar la lógica de negocio y reducir regresiones durante el refactor.

Para ejecutar las pruebas de pytest desde la raíz del repositorio:

```bash
python -m pytest
```

## Evolución del proyecto

La implementación inicial permitía consultar y actualizar productos desde WhatsApp. La migración a una API REST busca mantener esa utilidad y mejorar la separación de responsabilidades, el manejo de transacciones y la capacidad de extender el sistema.

El proyecto continúa en desarrollo.

## Autor

**Tobías Vélez** — Desarrollador backend

[GitHub](https://github.com/tobyv56)
