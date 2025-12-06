import json
from FileEditor import FileEditor


class JsonFileEditor(FileEditor):
    def __init__(self, file_path: str):
        super().__init__(file_path)
        self.data = None

    def open(self):
        with self.file_path.open("r", encoding="utf-8") as f:
            self.data = json.load(f)
        print(f"[JSON] File opened: {self.file_path}")

    def edit(self, **kwargs):
        # مثلا داده‌ جدید رو merge می‌کنیم
        if self.data is None:
            raise RuntimeError("File not opened yet.")
        self.data.update(kwargs)
        print(f"[JSON] Edited with: {kwargs}")

    def save(self):
        with self.file_path.open("w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)
        print(f"[JSON] File saved: {self.file_path}")
