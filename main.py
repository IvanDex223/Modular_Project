import json
import os
import asyncio
from utils import process_logic, translate_text

async def main():
    file_name = "MyData.json"
    if os.path.exists(file_name):
        try:
            with open(file_name, "r", encoding="utf-8") as f:
                data = json.load(f)
            a, b, c = data["numbers"]
            lang = data.get("lang", "uk")
            ui_name = "Українська" if lang == "uk" else "English"
            print(f"Мова: {ui_name}")
            print(f"Три числа a, b, c: {a} {b} {c}")
            task_desc = "Додатні возвести в куб, а від’ємні замінити на 0, порівняти додатні числа:"
            print(f"\n{await translate_text(task_desc, lang)}")
            res_nums, comp = process_logic(a, b, c)
            print(*(res_nums))
            if comp: print(comp)
        except: await first_run(file_name)
    else: await first_run(file_name)

async def first_run(file_name):
    try:
        nums_input = input("Введіть три числа a, b, c: ")
        nums = list(map(int, nums_input.split()))
        lang = input("Введіть мову інтерфейсу (uk/en): ").lower()
        with open(file_name, "w", encoding="utf-8") as f:
            json.dump({"numbers": nums, "lang": lang}, f)
        print(f"Дані збережено в файл {file_name}")
    except: print("Помилка введення.")

if __name__ == "__main__":
    asyncio.run(main())
    