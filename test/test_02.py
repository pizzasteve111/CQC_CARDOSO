# Archivo: `test_02_locators.py`

# - [ ] **2.1 Cuatro caminos al mismo elemento.** En `/login`, localizá el campo de usuario de cuatro formas: por label, por id con CSS, por atributo `name` con CSS y con XPath. Verificá que cada una encuentre exactamente un elemento.

# - [ ] **2.2 Varios elementos.** En `/add_remove_elements/`, agregá 3 elementos. Verificá que haya 3 botones "Delete", borrá el segundo y verificá que queden 2.
#   <details><summary>Pista</summary>

#   `nth` empieza en 0.
#   </details>

# - [ ] **2.3 Strict mode.** Con 3 botones "Delete" en pantalla, hacé click en el locator sin elegir cuál. Leé el error completo. Después convertilo en un test que pase, verificando que ese error ocurre.
#   <details><summary>Pista</summary>

#   `pytest.raises` con la clase `Error` de `playwright.sync_api`.
#   </details>

# - [ ] **2.4 Encadenar y filtrar.** En `/tables`, en la primera tabla, encontrá la fila que contiene "Doe" y "Jason" y verificá su email. No uses el número de fila.
#   <details><summary>Pista</summary>

#   Localizá la tabla, después sus filas (`tr`), y aplicá `filter(has_text=...)`. Se puede filtrar más de una vez.
#   </details>


# - [ ] **2.6 Locators relativos.** En `/login`, localizá el campo de contraseña como "el input que está debajo del label Password".
#   <details><summary>Pista</summary>

#   `:below(...)`. Puede haber más de un resultado: vienen ordenados por cercanía.
#   </details>

# **Para pensar:** ¿qué hace exactamente `page.locator("#no-existe")` si no llamás a ninguna acción? ¿Por qué los locators relativos son frágiles? De los cuatro caminos del 2.1, ¿cuál elegirías y por qué?