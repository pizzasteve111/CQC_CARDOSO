# Plantillas: Playwright + pytest

Estructuras que se repiten en casi todos los proyectos. Son moldes: reemplazá lo que está en `MAYUSCULAS` por lo tuyo. Los ejercicios están en [README.md](README.md).

**Contenido**

1. [Estructura de carpetas](#1-estructura-de-carpetas)
2. [Test básico](#2-test-básico)
3. [Test con varios datos](#3-test-con-varios-datos)
4. [Fixture](#4-fixture)
5. [conftest.py](#5-conftestpy)
6. [pytest.ini](#6-pytestini)
7. [Page Object](#7-page-object)
8. [Script sin pytest](#8-script-sin-pytest)
9. [Patrones `with expect_...`](#9-patrones-with-expect_)
10. [Diálogos](#10-diálogos)
11. [Contexto propio](#11-contexto-propio)
12. [Behave](#12-behave)
13. [Errores comunes](#13-errores-comunes)

---

## 1. Estructura de carpetas

Para empezar:

```
proyecto/
├── pytest.ini
├── conftest.py
└── test_ALGO.py
```

Cuando crece:

```
proyecto/
├── pytest.ini            # configuración de pytest
├── conftest.py           # fixtures compartidas
├── pages/                # Page Objects: cómo se usa cada página
│   ├── __init__.py
│   └── NOMBRE_page.py
└── tests/                # qué se verifica
    └── test_NOMBRE.py
```

Si los tests no encuentran `pages`, agregá `pythonpath = .` a `pytest.ini`.

---

## 2. Test básico

Todo test tiene tres partes: **preparar, actuar, verificar** (*Arrange, Act, Assert*).

```python
from playwright.sync_api import Page, expect


def test_QUE_DEBERIA_PASAR(page: Page):
    # Preparar
    page.goto("URL")

    # Actuar
    page.get_by_label("CAMPO").fill("VALOR")
    page.get_by_role("button", name="BOTON").click()

    # Verificar
    expect(page.get_by_text("RESULTADO")).to_be_visible()
```

- `page` la entrega `pytest-playwright`: no se crea ni se cierra a mano.
- El nombre describe el comportamiento: `test_login_con_clave_incorrecta_muestra_error`, no `test_1`.

---

## 3. Test con varios datos

```python
import pytest


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ("DATO_1", "RESULTADO_1"),
        ("DATO_2", "RESULTADO_2"),
    ],
)
def test_ALGO(page, entrada, esperado):
    ...
```

Corre un test independiente por fila. Los nombres del texto tienen que coincidir con los parámetros de la función.

---

## 4. Fixture

Prepara algo antes del test y, si hace falta, lo limpia después.

```python
import pytest


@pytest.fixture
def NOMBRE(page):
    # antes del test
    page.goto("URL")

    yield page          # lo que recibe el test

    # después del test, aunque haya fallado
    ...


def test_ALGO(NOMBRE):  # se pide por nombre, como parámetro
    ...
```

Si no hay nada que limpiar, usá `return` en lugar de `yield`.

| `scope` | Se crea una vez por |
|---|---|
| `"function"` (default) | Test |
| `"module"` | Archivo |
| `"session"` | Corrida completa |

Una fixture solo puede pedir otras de alcance igual o mayor. Por ejemplo, una de `"session"` no puede usar `page`, que es de `"function"`, pero sí `browser`.

---

## 5. conftest.py

pytest lo carga solo. Sus fixtures están disponibles en todos los tests de esa carpeta y sus subcarpetas, **sin importarlas**.

```python
import pytest


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    """Opciones del navegador: equivale a launch()."""
    return {**browser_type_launch_args, "OPCION": "VALOR"}


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Opciones de la sesión: equivale a new_context()."""
    return {**browser_context_args, "OPCION": "VALOR"}
```

El `{**original, ...}` conserva la configuración existente y le suma la tuya.

---

## 6. pytest.ini

```ini
[pytest]
testpaths = tests
pythonpath = .
base_url = https://MI-SITIO.com
addopts = --screenshot only-on-failure --tracing retain-on-failure
markers =
    smoke: pruebas rápidas e imprescindibles
```

- `testpaths` indica dónde buscar los tests. Borralo si no usás la carpeta `tests`.
- Con `base_url` alcanza con `page.goto("/login")`.
- `addopts` son opciones que se agregan siempre al comando.
- Los markers se usan con `@pytest.mark.smoke` y se corren con `pytest -m smoke`.
- Las trazas quedan en `test-results/` y se abren con `playwright show-trace RUTA.zip`.

---

## 7. Page Object

Una clase por página. Junta los locators y las acciones, así un cambio en el HTML se corrige en un solo lugar.

```python
# pages/NOMBRE_page.py
from playwright.sync_api import Page


class NombrePage:
    URL = "/RUTA"  # requiere base_url; si no, poné la URL completa

    def __init__(self, page: Page):
        self.page = page
        self.campo = page.get_by_label("CAMPO")
        self.boton = page.get_by_role("button", name="BOTON")
        self.mensaje = page.locator("#MENSAJE")

    def abrir(self) -> None:
        self.page.goto(self.URL)

    def HACER_ALGO(self, valor: str) -> None:
        self.campo.fill(valor)
        self.boton.click()
```

```python
# tests/test_NOMBRE.py
from playwright.sync_api import expect
from pages.NOMBRE_page import NombrePage


def test_ALGO(page):
    nombre_page = NombrePage(page)
    nombre_page.abrir()
    nombre_page.HACER_ALGO("VALOR")

    expect(nombre_page.mensaje).to_have_text("RESULTADO")
```

- Los locators se pueden definir en `__init__` porque son perezosos: ahí todavía no se busca nada.
- Es habitual dejar los `expect` en el test: la página sabe *cómo* se usa, el test sabe *qué* se espera.

---

## 8. Script sin pytest

```python
from playwright.sync_api import sync_playwright


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        try:
            page.goto("URL")
            ...
        finally:
            context.close()
            browser.close()


if __name__ == "__main__":
    main()
```

---

## 9. Patrones `with expect_...`

Para todo lo que ocurre **como consecuencia** de una acción. Siempre tiene la misma forma: la espera envuelve a la acción y el resultado se lee en `.value`, fuera del `with`.

```python
with page.expect_EVENTO() as info:
    ...  # la acción que lo provoca

resultado = info.value
```

| Evento | `.value` es |
|---|---|
| `expect_popup()` | La página nueva |
| `expect_download()` | La descarga (`.save_as("RUTA")`) |
| `expect_file_chooser()` | El selector (`.set_files("RUTA")`) |
| `expect_response("**/RUTA")` | La respuesta HTTP (`.status`, `.json()`) |

---

## 10. Diálogos

No siguen el patrón anterior: se registra una función **antes** de la acción.

```python
mensajes = []


def manejar(dialog):
    mensajes.append(dialog.message)
    dialog.accept()  # o dialog.dismiss()


page.once("dialog", manejar)
...  # la acción que lo provoca

assert mensajes == ["TEXTO_ESPERADO"]
```

El mensaje se guarda y se verifica después. Si el `assert` fallara dentro de la función, el diálogo podría quedar sin responder.

---

## 11. Contexto propio

Cuando un test necesita una sesión distinta o más de un usuario a la vez.

```python
def test_ALGO(browser):
    context = browser.new_context(OPCION="VALOR")
    try:
        page = context.new_page()
        ...
    finally:
        context.close()
```

Con `pytest-playwright` también existe la fixture `new_context`, que cierra sola los contextos que crea:

```python
def test_DOS_USUARIOS(new_context):
    page_a = new_context().new_page()
    page_b = new_context().new_page()
    ...
```

---

## 12. Behave

Alternativa a pytest con escenarios en lenguaje natural. Se instala con `python -m pip install behave` y se corre con `behave`.

```
features/
├── environment.py        # hooks: abrir y cerrar el navegador
├── NOMBRE.feature        # escenarios
└── steps/
    └── NOMBRE_steps.py   # código de cada paso
```

```gherkin
# features/NOMBRE.feature
Feature: FUNCIONALIDAD

  Scenario Outline: CASO
    Given ESTADO_INICIAL
    When ingreso "<dato>"
    Then veo "<resultado>"

    Examples:
      | dato   | resultado   |
      | DATO_1 | RESULTADO_1 |
      | DATO_2 | RESULTADO_2 |
```

```python
# features/steps/NOMBRE_steps.py
from behave import given, when, then
from playwright.sync_api import expect


@given("ESTADO_INICIAL")
def step_inicio(context):
    context.page.goto("URL")


@when('ingreso "{dato}"')
def step_accion(context, dato):
    ...


@then('veo "{resultado}"')
def step_verificacion(context, resultado):
    expect(context.page.get_by_text(resultado)).to_be_visible()
```

```python
# features/environment.py
from playwright.sync_api import sync_playwright


def before_all(context):
    context.pw = sync_playwright().start()
    context.browser = context.pw.chromium.launch()


def before_scenario(context, scenario):
    context.browser_context = context.browser.new_context()
    context.page = context.browser_context.new_page()


def after_scenario(context, scenario):
    context.browser_context.close()


def after_all(context):
    context.browser.close()
    context.pw.stop()
```

---

## 13. Errores comunes

| En lugar de | Usá | Motivo |
|---|---|---|
| `assert loc.is_visible()` | `expect(loc).to_be_visible()` | El primero mira una sola vez |
| `assert loc.count() == 3` | `expect(loc).to_have_count(3)` | Lo mismo |
| `time.sleep(3)` | `expect(...)` o `wait_for(...)` | La pausa fija es lenta o insuficiente |
| `loc.click` | `loc.click()` | Sin paréntesis no hace nada ni da error |
| `expect(loc)` | `expect(loc).to_...()` | Sin la condición no verifica nada |
| Tests que dependen de otros | Cada uno prepara lo suyo | Deben poder correr solos y en cualquier orden |


page.get_by_role("button", name="Delete")	Tipo de elemento y nombre visible
page.get_by_text("Delete")	Texto
page.get_by_label("Password")	Etiqueta del campo
page.locator("button.added-manually")	Selector CSS
page.locator("//button[text()='Delete']")	XPath