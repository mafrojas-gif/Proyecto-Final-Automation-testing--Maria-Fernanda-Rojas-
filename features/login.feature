@login
Feature: Inicio de sesion
    Background:
        Given que el usuario esta en la pagina de Login
    
    @positivo
    Scenario: Login exitoso
        When ingresa el usuario 'standard_user' y la contraseña 'secret_sauce'
        and hace click en el boton login
        Then deberia ingresar al inventario

    @negativo
    Scenario: Login invalido con contraseña incorrecta
        When ingresa el usuario 'standard_user' y la contraseña '12345'
        and hace click en el boton login
        Then deberia ver mensaje de error 'Epic sadface: Username and password do not match any user in this service'
    
    @negativo @regression
    Scenario Outline: Login invalido con diferentes usuarios
        When ingresa el usuario '<usuario>' y la contraseña '<password>'
        and hace click en el boton login
        Then deberia ver mensaje de error '<mensaje>'

        Examples:
            |usuario|password|mensaje|
            |standard_user|12345|Epic sadface: Username and password do not match any user in this service
            |standart_user|secret_sauce|Epic sadface: Username and password do not match any user in this service
            | VACIO |secret_sauce|Epic sadface: Username is required
            |standard_user| VACIO |Epic sadface: Password is required