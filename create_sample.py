
import pandas as pd
from pathlib import Path


data = pd.DataFrame({
    "Nombre": [
        "Ana",
        "Luis",
        "Ana",
        "Marta",
        "Pedro",
        "Carlos",
        "Laura",
        "Javier",
        " Ana "
    ],
    "Ciudad": [
        "Madrid",
        "Barcelona",
        "Madrid",
        "Valencia",
        "Madrid",
        "Sevilla",
        "Barcelona",
        "Valencia",
        "Madrid"
    ],
    "Producto": [
        "Portátil",
        "Ratón",
        "Portátil",
        "Teclado",
        "Monitor",
        "Ratón",
        "Portátil",
        "Teclado",
        "Portátil"
    ],
    "Ventas": [
        1200,
        25,
        1200,
        75,
        300,
        30,
        1100,
        None,
        1200
    ]
})

output_path = Path("data/input/ventas_prueba.xlsx")
output_path.parent.mkdir(parents=True, exist_ok=True)

data.to_excel(output_path, index=False)

print(f"Excel creado correctamente: {output_path}")
