# Общий компонент
class FileSystemComponent:
    def display(self):
        pass

    def get_size(self):
        pass


# Файл
class File(FileSystemComponent):
    def __init__(self, name, size):
        self.name = name
        self.size = size

    def display(self):
        print(f"File: {self.name} ({self.size} KB)")

    def get_size(self):
        return self.size


# Папка
class Directory(FileSystemComponent):
    def __init__(self, name):
        self.name = name
        self.children = []

    def add(self, component):
        if component not in self.children:
            self.children.append(component)
            print(f"Added {component.__class__.__name__}: {component.name} to {self.name}")
        else:
            print(f"{component.name} already exists in {self.name}")

    def remove(self, component):
        if component in self.children:
            self.children.remove(component)
            print(f"Removed {component.name} from {self.name}")
        else:
            print(f"{component.name} not found in {self.name}")

    def display(self):
        print(f"Directory: {self.name}")
        for child in self.children:
            child.display()

    def get_size(self):
        total = 0
        for child in self.children:
            total += child.get_size()
        return total


#  Клиентский код 
if __name__ == "__main__":
    # Создаём файлы
    file1 = File("resume.docx", 50)
    file2 = File("photo.png", 200)
    file3 = File("video.mp4", 1500)

    # Создаём папки
    folder1 = Directory("Documents")
    folder2 = Directory("Media")

    # Добавляем файлы и папки
    folder1.add(file1)
    folder2.add(file2)
    folder2.add(file3)

    root = Directory("Root")
    root.add(folder1)
    root.add(folder2)

    # Отображаем структуру
    root.display()

    # Общий размер
    print(f"\nTotal size of Root: {root.get_size()} KB")
