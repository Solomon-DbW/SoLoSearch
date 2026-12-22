from getInput import getInput
from pathlib import Path

def filenameSearch(filename):
    current_path = Path.cwd()
    entries = list(current_path.iterdir())
    full_paths = [str(entry) for entry in entries]
    relative_names = [entry.name for entry in entries]

    print(current_path, full_paths, relative_names)


filenameSearch("dave")
