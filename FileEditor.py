from abc import ABC, abstractmethod
from pathlib import Path


class FileEditor(ABC):
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)

    @abstractmethod
    def open(self):
        pass

    @abstractmethod
    def edit(self, **kwargs):
        pass

    @abstractmethod
    def save(self):
        pass
