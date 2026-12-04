Feature: inicio de sesion

    Background:
        Given que el usuario se encuentre en la pagina del login

    Scenario: Inicio de sesion exitoso
        When ingresa en los campos "usuario" y "contraseña"
        And hacer click en el boton de login
        Then deberia ingresar al inventario