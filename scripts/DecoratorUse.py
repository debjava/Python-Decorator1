'''
Created on Mar 17, 2024

@author: debad
'''
import datetime
import time


def Duration(function):
    def wrapper():
        startTime = datetime.datetime.now()
        
        function() # Actual Function/Method is called here without return statement
        
        endTime = datetime.datetime.now()
        timeDifference = (endTime - startTime)
        print("Time Taken : ", timeDifference)
    return wrapper

def DurationWithParams(function):
    def wrapper(*args):
        startTime = datetime.datetime.now()
        
        return function(*args) # Actual Function/Method is called here
        
        endTime = datetime.datetime.now()
        timeDifference = (endTime - startTime)
        print("Time Taken : ", timeDifference)
    return wrapper

@Duration
def executeBusinessLogic():
    print("Starting of logic")
    time.sleep(7)
    print("End of logic")
    
@DurationWithParams
def getAdditionsNo(num1, num2):
    time.sleep(5)
    return num1+num2

if __name__ == '__main__':
    executeBusinessLogic()
    print("Execution completed ...")
    result = getAdditionsNo(10,20)
    print(f"Result of two nos: {result}")