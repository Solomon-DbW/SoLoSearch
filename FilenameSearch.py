# from getInput import getInput
from pathlib import Path

def getPathsAndFilenames():
    currentPath = Path.cwd()
    entries = list(currentPath.iterdir())
    fullPaths = [str(entry) for entry in entries]
    relativeNames = [entry.name for entry in entries]

    # print(currentPath, fullPaths, relativeNames)

    return (currentPath, fullPaths, relativeNames)

def filenameSearch(searchTerm):
    currentPath, fullPaths, relativeNames = getPathsAndFilenames()

    matches = []

    for index, name in enumerate(relativeNames):
        if searchTerm in name:
            matches.append((name, fullPaths[index]))

    return matches

# currentPath, fullPaths, relativeNames = getPathsAndFilenames()
# matches                               = filenameSearch("put")
# #
# print(matches)
