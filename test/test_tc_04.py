from playwright.sync_api import Page, expect

base_url = "https://the-internet.herokuapp.com/"


def test_file_upload(page: Page, tmp_path):
    # Preparación: crear el archivo a subir
    archivo = tmp_path / "prueba.txt"
    archivo.write_text("hola")

    # Precondición: abrir la página principal
    page.goto(base_url)

    # Paso 1: click en "File Upload"
    page.get_by_role("link", name="File Upload").click()

    # Paso 2: elegir el archivo y subirlo
    page.locator("#file-upload").set_input_files(archivo)
    page.get_by_role("button", name="Upload").click()

    # Resultado esperado: el nombre es correcto
    expect(page.locator("#uploaded-files")).to_have_text("prueba.txt")