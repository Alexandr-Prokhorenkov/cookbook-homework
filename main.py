from __future__ import annotations
from typing import TypedDict
from pathlib import Path

class ShopItem(TypedDict):
    measure: str
    quantity: int

ShopList = dict[str, ShopItem]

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

cook_book = read_cook_book("recipes.txt")

def get_shop_list_by_dishes(
    dishes: list[str],
    person_count: int,
) -> ShopList:
    shop_list: ShopList = {}

    for dish in dishes:
        if dish not in cook_book:
            continue

        for ingredient in cook_book[dish]:
            name = ingredient["ingredient_name"]
            measure = ingredient["measure"]
            quantity = ingredient["quantity"] * person_count

            if name not in shop_list:
                shop_list[name] = {
                    "measure": measure,
                    "quantity": quantity,
                }
            else:
                shop_list[name]["quantity"] += quantity

    return shop_list


def count_lines(text: str) -> int:
    lines = text.split("\n")
    if lines and lines[-1] == "":
        return len(lines) - 1
    return len(lines)

def merge_files(input_dir: str | Path, filenames: list[str], output_file: str | Path) -> None:
    input_dir = Path(input_dir)
    output_file = Path(output_file)

    files_info: list[tuple[str, int, str]] = []

    for name in filenames:
        file_path = input_dir / name
        content = file_path.read_text(encoding="utf-8")
        line_count = count_lines(content)

        files_info.append((name, line_count, content.rstrip("\n")))

    files_info.sort(key=lambda x: x[1])

    result_parts: list[str] = []
    for name, line_count, content in files_info:
        result_parts.append(name)
        result_parts.append(str(line_count))
        result_parts.append(content)

    output_file.write_text("\n".join(result_parts) + "\n", encoding="utf-8")

if __name__ == "__main__":
    filenames = ["1.txt", "2.txt"] 
    merge_files("files", filenames, "result.txt")


