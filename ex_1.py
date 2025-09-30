#!/usr/bin/env python3

import os, json

def get_abspath(file_name: str)->str:
    try:
        BASE_PATH = os.path.dirname(os.path.abspath(__file__))
    except NameError:
        BASE_PATH = os.getcwd()
    return os.path.join(BASE_PATH, file_name)


def get_content_from_file(file_path: str)->list[dict[str, str]]:
    content = []
    try:
        with open(file_path, "r", encoding='utf-8') as f:
            content = json.load(f)
        return content
    except FileNotFoundError:
        print("File not founded")
        return [] 
    except json.JSONDecodeError:
        print("Invalid JSON format")
        return []
    



if __name__ == "__main__":
    file_name = "books_colection.json"
    file_path = get_abspath(file_name)
    print(file_path)
    data = get_content_from_file(file_path)
    print(data[0])