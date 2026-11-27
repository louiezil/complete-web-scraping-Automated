from openpyxl import Workbook
from mimetypes import guess_type
from pathlib import Path
import logging


def excel(dic_):
    try:
        if not dic_:
            return None, None
        wb = Workbook()
        ws = wb.active
        ws.append(["Dell Laptop Scrapping From Online Store"])
        for each, value in dic_.items():
            ws.append([f"{each}"])
            for spec, detail in value.items():
                ws.append([f"{spec}:{detail}"])
            ws.append([" ---  ----  ----  "])
        file_name = "dell_laptops.xlsx"
        type_, _ = guess_type(file_name)[0].split("/")
        new_folder = Path.cwd() / type_
        new_folder.mkdir(exist_ok=True)
        wb.save(f"{new_folder / file_name}")
        return new_folder, file_name
    except Exception as e:
        logging.error(f"error with excel:{e}")
        return None, None
