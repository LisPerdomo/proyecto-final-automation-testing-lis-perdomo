# Proyecto Final - Automatización QA

**Autora:** Lis Perdomo
**Formación:** Talento Tech - Automatización QA

## Descripción

Proyecto de automatización de pruebas funcionales para la aplicación web [SauceDemo](https://www.saucedemo.com/), desarrollado con Python, Selenium WebDriver y Pytest.

Incluye pruebas de interfaz de usuario (UI) y pruebas de servicios API utilizando la librería Requests. La arquitectura de interfaz implementa el patrón Page Object Model (POM).

## Objetivos

- Automatizar escenarios de inicio de sesión.
- Validar la visualización y navegación del catálogo.
- Verificar la incorporación de productos al carrito.
- Automatizar el proceso de checkout.
- Validar respuestas de servicios API mediante métodos GET, POST y DELETE.
- Generar reportes HTML de ejecución.
- Registrar logs y capturas de pantalla cuando ocurren fallos.

## Tecnologías utilizadas

- Python 3.10
- Selenium WebDriver
- Pytest
- Requests
- Pytest-HTML
- Google Chrome
- Git y GitHub
- GitHub Actions

## Estructura del proyecto

```text
proyecto-final-automation-testing-lis-perdomo/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── datos/
│   └── usuarios.json
│
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── api/
│   │   └── test_api.py
│   ├── conftest.py
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_inventory_navigation.py
│   ├── test_cart.py
│   └── test_checkout.py
│
├── utils/
│   └── funciones_auxiliares.py
│
├── logs/
├── reports/
├── screenshots/
│
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

## Casos de prueba

### Pruebas UI

- Inicio de sesión con credenciales válidas.
- Inicio de sesión con credenciales inválidas.
- Visualización del catálogo de productos.
- Verificación de elementos de navegación.
- Incorporación y validación de productos en el carrito.
- Finalización del proceso de compra (checkout).

Los datos de acceso se encuentran externalizados en `datos/usuarios.json`.

### Pruebas API

Se utiliza JSONPlaceholder como servicio de prueba.

- GET: obtener una publicación.
- GET: validar una publicación inexistente (404).
- POST: crear una publicación.
- DELETE: eliminar una publicación.

Las operaciones POST y DELETE de JSONPlaceholder son simuladas por el servicio.

## Instalación y configuración

### 1. Clonar el repositorio

```bash
git clone https://github.com/LisPerdomo/proyecto-final-automation-testing-lis-perdomo.git
```

### 2. Ingresar a la carpeta

```bash
cd proyecto-final-automation-testing-lis-perdomo
```

### 3. Crear un entorno virtual

```bash
python -m venv venv
```

### 4. Activar el entorno virtual

En Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Instalar dependencias

```bash
python -m pip install -r requirements.txt
```

## Ejecución de las pruebas

Para ejecutar todos los casos:

```bash
python -m pytest tests -v
```

Para ejecutar únicamente las pruebas UI:

```bash
python -m pytest tests --ignore=tests/api -v
```

Para ejecutar las pruebas API:

```bash
python -m pytest tests/api -v
```

Para ejecutar un archivo específico:

```bash
python -m pytest tests/test_login.py -v
```

## Reportes y evidencias

El proyecto utiliza Pytest-HTML para generar un reporte de ejecución en:

```text
reports/reporte.html
```

También se generan:

- Logs de ejecución en `logs/`.
- Capturas de pantalla de los tests fallidos en `screenshots/`.

## Integración continua

El proyecto incluye un workflow de GitHub Actions ubicado en:

```text
.github/workflows/tests.yml
```

Este workflow permite ejecutar las pruebas automáticamente ante los eventos configurados en el repositorio.

## Estado de las pruebas

Última ejecución local registrada:

- **10 pruebas aprobadas**
- **0 pruebas fallidas**

Tiempo de ejecución: 29,75 segundos.

---

Proyecto desarrollado como parte de la formación de Automatización QA de Talento Tech.