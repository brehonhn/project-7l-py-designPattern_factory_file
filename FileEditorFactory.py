from pathlib import Path
from FileEditor import FileEditor
from JsonFileEditor import JsonFileEditor
from XmlFileEditor import XmlFileEditor


class FileEditorFactory:
    @staticmethod
    def create_editor(file_path: str) -> FileEditor:
        suffix = Path(file_path).suffix.lower()

        if suffix == ".json":
            return JsonFileEditor(file_path)
        elif suffix == ".xml":
            return XmlFileEditor(file_path)
        else:
            raise ValueError(f"Unsupported file type: {suffix}")
