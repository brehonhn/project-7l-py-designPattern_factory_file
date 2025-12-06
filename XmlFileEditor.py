from FileEditor import FileEditor
import xml.etree.ElementTree as ET

class XmlFileEditor(FileEditor):
    def __init__(self, file_path: str):
        super().__init__(file_path)
        self.tree = None
        self.root = None

    def open(self):
        self.tree = ET.parse(self.file_path)
        self.root = self.tree.getroot()
        print(f"[XML] File opened: {self.file_path}")

    def edit(self, **kwargs):
        if self.root is None:
            raise RuntimeError("File not opened yet.")
        # به ریشه attribute اضافه می‌کنیم
        for key, value in kwargs.items():
            self.root.set(key, str(value))
        print(f"[XML] Edited with attributes: {kwargs}")

    def save(self):
        self.tree.write(self.file_path, encoding="utf-8", xml_declaration=True)
        print(f"[XML] File saved: {self.file_path}")
