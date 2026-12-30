# Guía de ejercicios: Playwright + pytest

Ejercicios de menor a mayor dificultad que cubren todo el temario del examen. No hay soluciones: cada uno dice qué lograr, cómo saber si está bien y, si te trabás, una pista plegada.

**Cómo usarla**

1. Intentalo sin abrir la pista.
2. Hacé que el test pase y después **hacelo fallar a propósito** (cambiá el texto esperado). Un test que nunca viste fallar no prueba nada.
3. Respondé la pregunta de "Para pensar" con tus palabras: apunta a la parte teórica.

Casi todo se practica en <https://the-internet.herokuapp.com>. En los ejercicios, `/login` significa esa dirección + `/login`. Es un sitio público y a veces responde lento: si algo falla de forma rara, probá abrirlo a mano.

---

## Nivel 0: Preparación

Desde la carpeta `practice`, en PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
python -m pip install pytest-playwright
python -m playwright install chromium
```

Comandos que vas a usar todo el tiempo:

| Comando | Para qué |
|---|---|
| `pytest playwright` | Correr todo |
| `pytest playwright/test_01_navegacion.py` | Correr un archivo |
| `pytest playwright -k login` | Solo los tests con "login" en el nombre |
| `pytest playwright --headed --slowmo 500` | Ver el navegador, en cámara lenta |
| `pytest playwright -s` | Mostrar los `print` |
| `playwright codegen <url>` | Grabar acciones y ver qué locators sugiere |

**Reglas de nombres:** los archivos empiezan con `test_` y las funciones también; si no, pytest no los encuentra. No llames `playwright.py` a ningún archivo ni pongas un `__init__.py` en esta carpeta: taparías a la librería.

- [ ] **0.1** Escribí un test sin navegador que verifique que `1 + 1 == 2`. Correlo, rompelo y leé el mensaje de error.

---

## Nivel 1: Navegación

Archivo: `test_01_navegacion.py`

- [ ] **1.1 Abrir una página.** Entrá a la página principal y verificá que el título sea `The Internet`.
  <details><summary>Pista</summary>

  Recibí `page` como parámetro del test. Mirá `page.goto` y `expect(page).to_have_title`.
  </details>

- [ ] **1.2 Atrás y adelante.** Desde la principal, hacé click en "Checkboxes". Volvé atrás, después adelante, y verificá la URL en cada paso.
  <details><summary>Pista</summary>

  `go_back`, `go_forward`, `expect(page).to_have_url`.
  </details>

- [ ] **1.3 Refrescar.** En `/add_remove_elements/`, agregá un elemento, refrescá y verificá que desapareció.
  <details><summary>Pista</summary>

  `page.reload` y `expect(...).to_have_count(0)`.
  </details>

- [ ] **1.4 Error HTTP.** Entrá a `/status_codes/404` y verificá que el código de respuesta sea 404.
  <details><summary>Pista</summary>

  `goto` devuelve algo. Guardalo.
  </details>

**Para pensar:** ¿por qué el 1.4 no lanza una excepción? ¿En qué casos sí la lanzaría `goto`?

---

## Nivel 2: Localizar elementos

Archivo: `test_02_locators.py`

- [ ] **2.1 Cuatro caminos al mismo elemento.** En `/login`, localizá el campo de usuario de cuatro formas: por label, por id con CSS, por atributo `name` con CSS y con XPath. Verificá que cada una encuentre exactamente un elemento.

- [ ] **2.2 Varios elementos.** En `/add_remove_elements/`, agregá 3 elementos. Verificá que haya 3 botones "Delete", borrá el segundo y verificá que queden 2.
  <details><summary>Pista</summary>

  `nth` empieza en 0.
  </details>

- [ ] **2.3 Strict mode.** Con 3 botones "Delete" en pantalla, hacé click en el locator sin elegir cuál. Leé el error completo. Después convertilo en un test que pase, verificando que ese error ocurre.
  <details><summary>Pista</summary>

  `pytest.raises` con la clase `Error` de `playwright.sync_api`.
  </details>

- [ ] **2.4 Encadenar y filtrar.** En `/tables`, en la primera tabla, encontrá la fila que contiene "Doe" y "Jason" y verificá su email. No uses el número de fila.
  <details><summary>Pista</summary>

  Localizá la tabla, después sus filas (`tr`), y aplicá `filter(has_text=...)`. Se puede filtrar más de una vez.
  </details>

- [ ] **2.5 XPath hacia arriba.** Resolvé el 2.4 con un único XPath que parta de la celda "Jason" y suba hasta su fila.
  <details><summary>Pista</summary>

  El eje `ancestor`.
  </details>

- [ ] **2.6 Locators relativos.** En `/login`, localizá el campo de contraseña como "el input que está debajo del label Password".
  <details><summary>Pista</summary>

  `:below(...)`. Puede haber más de un resultado: vienen ordenados por cercanía.
  </details>

**Para pensar:** ¿qué hace exactamente `page.locator("#no-existe")` si no llamás a ninguna acción? ¿Por qué los locators relativos son frágiles? De los cuatro caminos del 2.1, ¿cuál elegirías y por qué?

---

## Nivel 3: Interactuar

Archivo: `test_03_interaccion.py`

- [ ] **3.1 Login.** En `/login`, entrá con `tomsmith` / `SuperSecretPassword!` y verificá el mensaje de éxito.

- [ ] **3.2 Login fallido, con varios datos.** Un solo test que cubra usuario incorrecto y contraseña incorrecta, cada uno con su mensaje.
  <details><summary>Pista</summary>

  `@pytest.mark.parametrize`.
  </details>

- [ ] **3.3 Doble click.** En `/add_remove_elements/`, hacé un doble click en "Add Element". Antes de correrlo, predecí cuántos botones "Delete" aparecen.

- [ ] **3.4 Click por JavaScript.** Repetí un click en "Add Element", pero ejecutándolo con JS.
  <details><summary>Pista</summary>

  `locator.evaluate`.
  </details>

- [ ] **3.5 Atributos.** En la página principal, obtené el `href` del enlace "Checkboxes" y verificalo.

- [ ] **3.6 Valor inicial y valor actual.** En `/login`, escribí un usuario. Compará lo que devuelven `get_attribute("value")` e `input_value()`.

- [ ] **3.7 Checkbox y select.** En `/checkboxes`, dejá los dos marcados. En `/dropdown`, elegí "Option 2" y verificá la selección.

- [ ] **3.8 Subir un archivo.** En `/upload`, subí un archivo de texto y verificá que aparezca su nombre.
  <details><summary>Pista</summary>

  `set_input_files`. La fixture `tmp_path` de pytest te da una carpeta temporal donde crear el archivo.
  </details>

**Para pensar:** ¿qué verifica un click normal que el click por JS se saltea? ¿Cuándo usarías `press_sequentially` en lugar de `fill`?

---

## Nivel 4: Esperas

Archivo: `test_04_esperas.py`

- [ ] **4.1 Contenido que tarda.** En `/dynamic_loading/2`, pulsá "Start" y verificá que aparezca `Hello World!`. Si falla, leé el error: ¿cuánto esperó? Arreglalo **sin** `wait_for_timeout` ni `time.sleep`.
  <details><summary>Pista</summary>

  Las aserciones tienen un timeout por defecto distinto al de las acciones, y se puede cambiar.
  </details>

- [ ] **4.2 Esperar que desaparezca.** En la misma página, esperá a que el indicador de carga se oculte antes de verificar el texto.
  <details><summary>Pista</summary>

  `wait_for(state=...)` o `expect(...).to_be_hidden`.
  </details>

- [ ] **4.3 Auto-waiting.** En `/dynamic_controls`, pulsá "Enable" y escribí en el campo en la línea siguiente, sin ninguna espera explícita. Debería funcionar.

- [ ] **4.4 La trampa.** En `/dynamic_loading/2`, después de "Start", usá `is_visible()` con un `assert` común. Observá qué pasa y explicá por qué.

- [ ] **4.5 Timeout corto.** Buscá un elemento inexistente con un timeout de 1 segundo y verificá que se lance `TimeoutError`.
  <details><summary>Pista</summary>

  Importalo de `playwright.sync_api`: el `TimeoutError` de Python es otra clase.
  </details>

**Para pensar:** ¿en qué momento empieza la espera? En el 4.3, ¿qué condiciones esperó `fill` antes de escribir?

---

## Nivel 5: iFrames, alertas y pestañas

Archivo: `test_05_contextos.py`

- [ ] **5.1 Alert.** En `/javascript_alerts`, aceptá el primer diálogo. Verificá el texto del diálogo y el resultado en la página.
  <details><summary>Pista</summary>

  Registrá el listener con `page.once("dialog", ...)` **antes** del click.
  </details>

- [ ] **5.2 Confirm y prompt.** Cancelá el confirm. En el prompt, escribí tu nombre y aceptá. Verificá ambos resultados.

- [ ] **5.3 Sin listener.** Dispará el confirm sin registrar nada. ¿Qué resultado muestra la página?

- [ ] **5.4 Click derecho.** En `/context_menu`, hacé click derecho en el recuadro y verificá el mensaje de la alerta.

- [ ] **5.5 Pestaña nueva.** En `/windows`, abrí la pestaña nueva, verificá su contenido, cerrala y comprobá que la original sigue funcionando.
  <details><summary>Pista</summary>

  `with page.expect_popup() as info:`
  </details>

- [ ] **5.6 Frames anidados.** En `/nested_frames`, leé el texto del frame del medio ("MIDDLE"), que está dentro de otro frame.
  <details><summary>Pista</summary>

  Mirá el atributo `name` de cada frame en las DevTools y encadená `frame_locator`.
  </details>

**Para pensar:** ¿por qué `expect_popup` envuelve al click en vez de ir después? ¿Cómo se "vuelve" de un iframe? ¿Qué pasa si el listener no acepta ni descarta el diálogo?

---

## Nivel 6: Configuración, autenticación y cookies

Archivo: `test_06_contexto_y_cookies.py`

- [ ] **6.1 Basic auth.** Verificá que entrás a `/basic_auth` con `admin` / `admin`.
  <details><summary>Pista</summary>

  `http_credentials` se define al crear el contexto. Pedí la fixture `browser` y creá uno propio (¡y cerralo!).
  </details>

- [ ] **6.2 Basic auth con header.** Lo mismo, armando vos el header `Authorization`.

- [ ] **6.3 Configurar el navegador.** Creá un contexto con viewport de 800x600 e idioma `es-AR`. Verificá ambos desde la página.
  <details><summary>Pista</summary>

  `page.viewport_size` y `page.evaluate("navigator.language")`.
  </details>

- [ ] **6.4 Agregar y editar una cookie.** Agregá la cookie `tema=claro`, verificala, cambiala a `oscuro` y comprobá que siga habiendo **una sola** con ese nombre.

- [ ] **6.5 Eliminar una cookie.** Borrá solo `tema` y verificá que las demás sigan.

- [ ] **6.6 Cerrar sesión borrando cookies.** Hacé login, borrá todas las cookies y refrescá `/secure`. ¿Adónde te manda?

- [ ] **6.7 Aislamiento.** Creá dos contextos, agregá una cookie en uno y verificá que el otro no la tiene.

**Para pensar:** ¿qué se configura en `launch()` y qué en `new_context()`? ¿Por qué cambiar el `path` de una cookie no la edita?

---

## Nivel 7: Organizar los tests

- [ ] **7.1 Ciclo de vida a mano.** En un script aparte, **sin pytest**, abrí el navegador, imprimí el título de una página y cerrá todo correctamente. Probalo con y sin headless.
  <details><summary>Pista</summary>

  `with sync_playwright() as p:`
  </details>

- [ ] **7.2 Fixture propia.** Creá una fixture que entregue la página ya logueada y usala en dos tests.

- [ ] **7.3 `conftest.py`.** Mové la fixture a `conftest.py` y comprobá que funciona sin importarla.

- [ ] **7.4 Configuración global.** Sobrescribí la fixture `browser_context_args` para que todos los tests usen el mismo viewport.

- [ ] **7.5 Page Object.** Creá una clase `LoginPage` con sus locators y un método para iniciar sesión. Reescribí el 3.1 y el 3.2 con ella.

**Para pensar:** ¿en qué orden se cierran página, contexto y navegador? ¿Qué te da hecho `pytest-playwright` que en el 7.1 tuviste que hacer vos?

---

## Desafío final

Sin pistas y sin mirar ejercicios anteriores, en un único archivo:

1. Hacé login en `/login` y verificá que entraste.
2. En la misma sesión, abrí `/windows` y pasá a la pestaña nueva.
3. Volvé a la original y, en `/tables`, obtené el email de "Conway".
4. Escribí ese email en un archivo y subilo en `/upload`.
5. Aceptá el prompt de `/javascript_alerts` ingresando ese email.
6. Borrá las cookies y verificá que `/secure` ya no te deja entrar.

Si te sale sin consultar nada, vas muy bien para la parte práctica.

---

## Progreso por tema del examen

| Tema | Ejercicios |
|---|---|
| Navegación | 1.1 a 1.4 |
| iFrames, alertas, pestañas | 5.1 a 5.6 |
| Capabilities y headless | 6.3, 7.1, 7.4 |
| Driver instance | 7.1 |
| Autorización básica | 6.1, 6.2 |
| Localización (CSS, XPath, uno o varios) | 2.1 a 2.3, 2.5 |
| Locators relativos y encadenados | 2.4, 2.6 |
| Clicks | 3.3, 3.4, 5.4 |
| Atributos y texto | 3.1, 3.5, 3.6 |
| Subir archivos | 3.8 |
| Esperas | 4.1 a 4.5 |
| Cookies | 6.4 a 6.7 |
