# Pre-entrega Automatizacion QA - Maria Fernanda Rojas

## Descripcion 

Proyecto de automatización de pruebas desarrollado con Python, Selenium WebDriver, Pytest y Requests.

El objetivo es validar funcionalidades de la Web SauceDemo mediante pruebas automatizadas de interfaz de usuario (UI) y realizar pruebas de API utilizando Requests, tambien se utiliza el registro de la ejecucion con logging

## Tecnologias  Usadas
- Python 
- Selenium Webdriver
- Pytest
- Pytest HTML
- Logging
- GitHub

# Instalacion
Clonar el repositorio:
`git clone URL_DEL_REPOSITORIO`

Ingresar al proyecto:
`cd nombre-del-proyecto`

Instalar dependencias:
`pip install -r requirements.txt `

# Pruebas Implementadas
## Pruebas UI
Login
- Login exitoso con credenciales válidas.
- Login fallido con credenciales inválidas.
- Ejecución parametrizada mediante archivo CSV.

Inventario
- Validación del título de la página.
- Verificación de productos visibles.
- Validación de elementos de interfaz (menú y filtro).

Carrito
- Agregado de productos utilizando datos obtenidos desde archivo JSON.
- Validación de nombre y precio de los productos agregados.

Pruebas API
- Login exitoso.
- Login sin contraseña.
- Login sin email.
- Creación de usuario.
- Obtención de usuario.
- Eliminación de usuario.

## Reportes

El proyecto genera reportes HTML con el resultado de la ejecución de las pruebas. Los reportes incluyen: Estado de las pruebas y evidencias de fallos mediante screenshots. 

## Logging

Se implementó logging para registrar los eventos durante la ejecución de las pruebas. Los niveles utilizados son: 
 - logger.info()
 - logger.warning()
 - logger.error()
 - logger.critical()