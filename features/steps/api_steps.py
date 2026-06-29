from behave import given,when,then
import requests

headers = {
    "x-api-key" : "pub_fc35b35d21118edab4e478d9a3205cdf2ae3dfababa42ecd0477e221ee111168"
}
@given("la API de Regres esta disponible")
def step_impl(context): 
    context.base_url = "https://reqres.in/api"

#Scenario 1
@when("realizar un login valido")
def step_impl(context):
    body = {
        "email": "eve.holt@reqres.in", 
        "password": "cityslicka"
    }
    context.response = requests.post(
                        f"{context.base_url}/login",
                        headers=headers,
                        json=body
    )

@then("el status code debe ser {status_code:d}") # Esto convierte el valor en un entero  :d
def step_impl(context, status_code):
    print(f"status:{context.response.status_code}")
    assert context.response.status_code == status_code

#Scenario 2
@when("realizar un login sin contraseña")
def step_impl(context):
    body = {
        "email": "eve.holt@reqres.in", 
    }
    context.response = requests.post(
                        f"{context.base_url}/login",
                        headers=headers,
                        json=body
    )
@then("el mensaje de error debe ser '{mensaje}'")
def step_impl(context,mensaje):
    body = context.response.json()
    assert body["error"] == mensaje




