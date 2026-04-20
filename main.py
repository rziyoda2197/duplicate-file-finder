import os

def top_duplicate_files(root_dir):
    duplicate_files = {}
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            file_path = os.path.join(root, file)
            file_size = os.path.getsize(file_path)
            if file in duplicate_files:
                duplicate_files[file].append(file_path)
            else:
                duplicate_files[file] = [file_path]
    return {file: paths for file, paths in duplicate_files.items() if len(paths) > 1}

def main():
    root_dir = input("Katalog nomini kiriting: ")
    duplicate_files = top_duplicate_files(root_dir)
    for file, paths in duplicate_files.items():
        print(f"Fayl: {file}")
        for path in paths:
            print(f"  - {path}")

if __name__ == "__main__":
    main()
```

Kodda quyidagilar qo'llaniladi:

- `os` moduli fayl ishlash uchun ishlatiladi.
- `os.walk()` funksiyasi katalogning barcha fayllarini o'qib chiqadi.
- Fayl o'zgaruvchisi `file` fayl nomini, `file_path` faylning to'liq yo'lini, `file_size` fayl hajmini ifodalaydi.
- Fayl nomi `file` katalogda topilgan bo'lsa, uning ro'yxatiga qo'shiladi.
- Fayl nomi ro'yxatida uchta yoki undan ko'p marta uchraydi, faqat uning ro'yxatiga qo'shiladi.
- `main()` funksiyasi katalog nomini so'raydi, keyin `top_duplicate_files()` funksiyasiga kiritadi va natijani chiqaradi.
- `if __name__ == "__main__":` qismi kodni boshqa modullardan import qilishdan oldin ishga tushirish uchun ishlatiladi.
