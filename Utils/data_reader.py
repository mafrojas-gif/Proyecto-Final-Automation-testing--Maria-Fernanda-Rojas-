# Esto es el lector de CSV y JSON
import csv
import json

def read_users_csv():
    with open("data/users.csv", newline="") as file: # newline -> Evita las lineas vacias 
        reader = csv.DictReader(file)
        return list(reader)
    
def read_products_json():
    with open("data/products.json") as file:
        return json.load(file)

    