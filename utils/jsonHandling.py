import json


def getJsonFileValues(filePath):
    with open(filePath) as data:
        creds=json.load(data)
        return creds
