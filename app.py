from pathlib import Path
import shutil

rules = {
    "Documents": ["pdf", "docx", "doc", "txt", "xlsx", "pptx"],
    "Images": ["jpg", "png", "gif", "jpeg", "bmp", "webp"],
    "Audio": ["mp3", "wav"],
    "Video": ["mp4", "avi", "mkv", "mov"],
    "Code": ["py", "js", "html", "css", "java"],
    "Data": ["csv", "xml", "sav"]
}

route = Path("/home/team-silvester/Escritorio/orden/")
# la ruta es para probar, en producción se cragará con un input()

for category in rules.keys():
    folder = route / category
    folder.mkdir(exist_ok=True)

for element in route.iterdir():
    if element.is_file():
        for key, value in rules.items():
            if element.suffix.lstrip(".").lower() in value:
                shutil.move(element, route/key)
                # En teoría route/key debería ser la misma ruta que route/folder para cada extensión
                break
        else:
            # Lógica de búsqueda de archivos desconocidos con MIMETYPE
            pass
    elif element.is_dir():
        # Si es una carpeta la ignora directamente
        continue
