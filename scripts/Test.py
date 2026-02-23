'''
Created on Mar 17, 2024

@author: debad
'''
def showArgs(* args):
    for arg in args:
        print(f"Arg value: {arg}")

def showKwArgs(** kwargs):
    for key, value in kwargs.items():
        print(f"key: {key} and value:{value}")

if __name__ == '__main__':
    showArgs(1,2,3)
    showKwArgs(key1="val1",ley2="val2")
    