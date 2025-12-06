from FileEditorFactory import FileEditorFactory


def process_file(file_path: str):
    editor = FileEditorFactory.create_editor(file_path)

    editor.open()

    # اینجا برنامه‌ی اصلی لازم نیست بدونه JSON است یا XML
    # فقط با رابط FileEditor کار می‌کند
    editor.edit(author="Ali", version="1.0")
    editor.save()


# مثال:
process_file("./files/data.json")
process_file("./files/data.xml")
