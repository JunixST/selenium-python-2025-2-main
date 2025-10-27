from behave import given, when, then
from pages.imdb_page import IMDbPage

@given('que estoy en la página principal de IMDb')
def step_open_imdb(context):
    context.page = IMDbPage(context)
    context.page.open()

@when('busco la película "{titulo}"')
def step_search_movie(context, titulo):
    context.page.search_movie(titulo)

@when('abro el primer resultado')
def step_open_first_result(context):
    context.page.open_first_result()

@then('debería ver el título y la calificación correctamente')
def step_verify_title_rating(context):
    title, rating = context.page.get_title_and_rating()
    assert "Inception" in title, f"❌ Título incorrecto: {title}"
    assert rating.replace('.', '', 1).isdigit(), f"❌ Calificación no numérica: {rating}"
    print(f"✅ '{title}' tiene una calificación de {rating}")
    context.page.close()
