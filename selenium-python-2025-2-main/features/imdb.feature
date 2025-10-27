Feature: Buscar película en IMDb

  Scenario: Verificar el título y la calificación de "Inception"
    Given que estoy en la página principal de IMDb
    When busco la película "Inception"
    And abro el primer resultado
    Then debería ver el título y la calificación correctamente
