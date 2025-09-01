#!/usr/bin/env python3
import tarfile
import os
from datetime import datetime
import argparse

def create_backup(source_dir, dest_dir):
    # Создаем имя файла с текущей датой и временем
    current_date = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    backup_name = f"backup_{os.path.basename(source_dir)}_{current_date}.tar.gz"
    backup_path = os.path.join(dest_dir, backup_name)

    # Создаем архив
    try:
        with tarfile.open(backup_path, "w:gz") as tar:
            tar.add(source_dir, arcname=os.path.basename(source_dir))
        print(f"[+] Резервная копия успешно создана: {backup_path}")
    except Exception as e:
        print(f"[-] Ошибка при создании резервной копии: {e}")

if __name__ == "__main__":
    # Настройка парсера аргументов командной строки
    parser = argparse.ArgumentParser(description='Создание резервной копии директории.')
    parser.add_argument('source', help='Путь к исходной директории')
    parser.add_argument('dest', help='Путь к директории для сохранения бэкапа')
    args = parser.parse_args()

    # Проверяем, существуют ли директории
    if not os.path.isdir(args.source):
        print(f"[-] Ошибка: Директория '{args.source}' не существует.")
        exit(1)

    if not os.path.isdir(args.dest):
        print(f"[-] Ошибка: Директория '{args.dest}' не существует.")
        exit(1)

    create_backup(args.source, args.dest)
