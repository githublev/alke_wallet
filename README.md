# Alke Wallet - Plataforma de Gestión Financiera

Este proyecto es una billetera digital robusta construida con **Django**, diseñada para gestionar clientes, cuentas y transacciones con una estética moderna y premium.

## 🚀 Arquitectura del Proyecto

- **Estructura ORM**:
  - `Cliente`: Relación **One-to-One** con el modelo `User` de Django.
  - `Cuenta`: Relación **Many-to-One** con `Cliente`.
  - `Transaccion`: Relación **Many-to-One** con `Cuenta` y **Many-to-Many** con `Categoria`.
- **Base de Datos**: Configurado para **SQLite** en desarrollo y listo para **PostgreSQL** mediante variables de entorno (archivo `.env`).
- **Seguridad**: Implementación de Mixins de autenticación (`LoginRequiredMixin`) y protección **CSRF** en todos los formularios.

## 🛠️ Instalación y Ejecución Local

1.  **Clonar y configurar entorno**:
    ```bash
    git checkout -b main
    cd alke_wallet
    ```
2.  **Instalar dependencias**:
    ```bash
    pip install django psycopg2-binary dj-database-url python-dotenv
    ```
3.  **Ejecutar migraciones**:
    ```bash
    python manage.py migrate
    ```
4.  **Cargar datos iniciales (Demo)**:
    ```bash
    python seed.py
    ```
5.  **Iniciar servidor**:
    ```bash
    python manage.py runserver
    ```
    - **Credenciales Admin**: `admin` / `admin123`

## 📊 Informe de Pruebas

- **ORM**: Se verificó la consistencia de las relaciones Many-to-Many agregando categorías a transacciones mediante el Admin.
- **Consultas Raw**: Se implementó un script de utilidad en `gestion/utils.py` que demuestra el uso de `.raw()` y cursores de conexión.
- **CRUD**: Las vistas basadas en clases han sido testeadas para las operaciones de creación, edición y visualización de cuentas.

## 🌿 Estructura de Ramas Git (Recomendada)
- `main`: Rama estable lista para producción.
- `feature/modelos`: Desarrollo inicial de la lógica de negocio y base de datos.
- `feature/crud`: Implementación de la interfaz de usuario y vistas de gestión.
