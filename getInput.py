from FilenameSearch import filenameSearch
from stringOccurenceSearch import stringOccurenceSearch

searchTypes = ["Filename", "String occurence"]

searchTypeNum = int(input("Enter what search you want: \n(1): File name search \n(2): String occurence search:\n"))

if searchTypeNum == 1:
    searchTerm = input("Enter the filename to search for:\n")
    print(filenameSearch(searchTerm))

elif searchTypeNum == 2:
    searchTerm = input("Enter the string to search for:\n")
    print(stringOccurenceSearch(searchTerm))

