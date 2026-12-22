from re import search


def getInput():
    searchTypes = ["Filename", "String occurence"]

    searchTypeNum = int(input("Enter what search you want: \n(1): File name search \n(2): String occurence search:\n"))

    searchTerm = input("Enter the search term:\n")

    return (searchTypes[searchTypeNum - 1], searchTerm)

print(getInput())
