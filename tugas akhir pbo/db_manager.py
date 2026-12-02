import json
import os

FILE_DATA = "data.json"


def load_data():
    """Membaca daftar data dari file JSON.

    Return:
        list: Isi file JSON sebagai list of dictionary.
              Mengembalikan list kosong jika file tidak ada atau rusak.
    """
    try:
        with open(FILE_DATA, "r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            return []
        return data
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []


def save_data(data):
    """Menyimpan daftar data ke file JSON.

    Args:
        data (list): List of dictionary yang akan disimpan.
    """
    with open(FILE_DATA, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)
