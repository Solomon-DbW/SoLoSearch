from FilenameSearch import filenameSearch 

def stringOccurenceSearch(searchTerm):
    matches = filenameSearch(searchTerm)
    # print(matches)

    relativeNames = [match[0] for match in matches]
    # print(relativeNames)

    fullPaths = [match[1] for match in matches]
    # print(fullPaths)

    occurences = []

    for filename in relativeNames:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
            # print(filename, lines)

            for lineNumber, line in enumerate(lines):
                if searchTerm in line:
                    occurences.append((f"In {filename}",f"Line {lineNumber}", line))

    return occurences

    # print(occurences)

# stringOccurenceSearch("rch")
