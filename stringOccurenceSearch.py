from pathlib import Path
from FilenameSearch import filenameSearch 

def stringOccurenceSearch(searchTerm):
    currentPath = Path.cwd()
    # matches = filenameSearch(currentPath)
    entries = list(currentPath.iterdir())
    # nonDirs = [not Path(path).is_dir() for path in entries]
    nonDirs = []

    for path in entries:
        if not Path(path).is_dir():
            nonDirs.append(path)

    # print(f"Nondirs = {nonDirs}")
    # print(matches)
    # print(entries)

    relativeNames = [entry.name for entry in nonDirs]
    # print(relativeNames)

    fullPaths = [str(entry) for entry in entries]
    # print(fullPaths)

    occurences = []

    for filename in relativeNames:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
            # print(filename, lines)

            for lineNumber, line in enumerate(lines):
                if searchTerm in line.strip("\n"):
                    occurences.append((f"In {filename}",f"Line {lineNumber}", line.replace("\n", "")))

    return occurences

    # print(occurences)

# stringOccurenceSearch("rch")
