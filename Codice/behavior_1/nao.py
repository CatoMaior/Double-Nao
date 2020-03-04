def XYToN(coords, width):
    if coords[0] < width:
        return width * coords[1] + coords[0]
    else:
        raise IndexError

def NToXY(n, width):
    x = n % width
    y = int((n - x) / width)
    return (x, y)

class NaoClass:

    def __init__(self, mapList, pathsMatrix, initialPosition, guardSchedule, reminders, roomsAndCoords, baseCoords, mailCredentials, doorCoords):
        self.mapList = mapList
        self.pathsMatrix = mapPaths
        self.posXY = initialPosition
        self.guardSchedule = guardSchedule
        self.reminders = reminders
        self.pathToPosition = initialPosition
        self.nextRoom = ""
        self.isRotated = False
        self.roomsAndCoords = roomsAndCoords
        self.baseCoords = baseCoords
        self.baseToDoorAngle = self.calcAngle(doorCoords)
        self.nightEntries = False
        self.goingToRemind = False
        self.mailCredentials = mailCredentials
        
    def getPathTo(self, lastNodeXY):
        initialNode = XYToN(self.posXY, len(self.mapList[0]))
        path = []
        path.append(lastNode)
        while not initialNode == lastNode:
            predecessorNode = self.pathsMatrix[initialNode, lastNode]
            path.append(predecessorNode)
            lastNode = predecessorNode
        path = path[: len(path) - 1]
        path.reverse()
        return path
        
    def calcAngle(self, coords):
        from math import atan, abs
        from almath import PI
        tang = abs((self.posXY[1] - self.baseCoords[1]) / (self.posXY[0] - self.baseCoords[0]))
        angle = 0
        if self.posXY[0] <= coords[0]:
            if self.posXY[0] <= coords[0]:
                angle = PI / 2 - atan(tang)
            else:
                angle = PI / 2 - atan(tang)
        else:
            if self.posXY[0] <= coords[0]:
                    angle =  - atan(1/tang)
                else:
                    angle = PI - atan(1/tang)
        return angle
                            











