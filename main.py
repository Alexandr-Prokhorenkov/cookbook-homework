from __future__ import annotations
from typing import TypedDict
from pathlib import Path

class Ingredient(TypedDict):
    ingredient_name: str
    quantity: int
    measure: str

CookBook = dict[str, list[Ingredient]]

def read_cook_book(recipes_path: str | Path) -> CookBook:
    recipes_path = Path(recipes_path)

    with recipes_path.open("r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    cook_book: CookBook = {}
    i = 0

    while i < len(lines):
        dish_name = lines[i]
        i += 1

        ingredients_count = int(lines[i])
        i += 1

        ingredients: list[Ingredient] = []
        for _ in range(ingredients_count):
            parts = [p.strip() for p in lines[i].split("|")]
            i += 1

            ingredients.append(
                {
                    "ingredient_name": parts[0],
                    "quantity": int(parts[1]),
                    "measure": parts[2],
                }
            )

        cook_book[dish_name] = ingredients

    return cook_book

