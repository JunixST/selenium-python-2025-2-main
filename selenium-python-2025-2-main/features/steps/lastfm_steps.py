from behave import given, when, then
from pages.lastfm_page import LastFMPage

@given('que estoy en la página principal de Last.fm')
def step_open_lastfm(context):
    context.page = LastFMPage(context)
    context.page.open()

@when('busco el artista "{artista}"')
def step_search_artist(context, artista):
    context.page.search_artist(artista)

@when('abro el primer resultado')
def step_open_first_result(context):
    context.page.open_first_result()

@then('debería ver la fecha de su último lanzamiento')
def step_verify_last_release(context):
    assert context.page.has_last_release(), "❌ No se encontró el último lanzamiento."
    print("✅ Último lanzamiento visible correctamente.")
    context.page.close()
