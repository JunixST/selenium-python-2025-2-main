Feature: Buscar artista en Last.fm

  Scenario: Verificar el último lanzamiento de Bruno Mars
    Given que estoy en la página principal de Last.fm
    When busco el artista "Bruno Mars"
    And abro el primer resultado
    Then debería ver la fecha de su último lanzamiento
