'''
Created on Mar 23, 2024

@author: debad
'''

# def decoration(*args, **kwargs):
#     print("Inside decoration ...")
#     for arg in args:
#         print("Value of Arg: ", arg)
#     for key, value in kwargs.items():
#         print(key,"<=======>" ,value)
#
#     def wrapper(*fargs, **fkwargs):
#         print("Inside wrapper ...")
#         for arg in fargs:
#             print("Value of Arg: ", arg)
#         for key, value in fkwargs.items():
#             print(key,"<=======>" ,value)
#     return wrapper
        
# def decorator_with_args(*args, **kwargs):
#     for arg in args:
#         print("Value of Arg: ", arg)
#     for key, value in kwargs.items():
#         print(key,"<=======>" ,value)
#
#     def actual_decorator(func):
#         def wrapper( *args, **kwargs):
#             for arg in args:
#                 print("Value of Arg in wrapper: ", arg)
#             for key, value in kwargs.items():
#                 print(key,"<===warapper====>" ,value)
#             return func(* args, ** kwargs)
#
#         return wrapper
#     return actual_decorator

    
# @decoration("deco-1", "deco-2",item1="pencil", item2="Hati")
# decorator_with_args("deco-1", "deco-2",item1="pencil", item2="Hati")
# def performOp(a, b, c, **kwargs):
#     print("Function perfmOp executed ...")
#     print(a+"---"+b+"---"+c)
#     for key, value in kwargs.items():
#         print(key,"<=======>" ,value)
#     return "Hello"
    

def printall(func):
    def inner(*args, **kwargs):
        print ('Arguments for args: {}'.format(args))
        print ('Arguments for kwargs: {}'.format(kwargs))
        return func(*args, **kwargs)
    return inner

def printDecorator(*args, **kwargs):
    for arg in args:
        print("Print Decorator Value of Arg: ", arg)
    for key, value in kwargs.items():
        print(key,"<====Print Decorator===>" ,value)
    
    def decoratorWrapper(func):
        
        def wrapper( *args, **kwargs):
            for arg in args:
                print("Value of Arg in wrapper: ", arg)
            for key, value in kwargs.items():
                print(f"key and value in kwargs: {key}---{value}")
                # print(key,"<===warapper====>" ,value)
            return func(* args, ** kwargs)

        return wrapper
        
    return decoratorWrapper
        

@printDecorator('a','b', fruit='apple', animal='elephant')
def random_func(a, b, **kwargs):
    return a * b

if __name__ == '__main__':
    # decoration('a','b', fruit='apple', animal='elephant')
    # performOp("param-1", "param-2", "param-3", key1="val-1", key2="val-2")
    a = random_func(2, 2, key1="val-1", key2="val-2")
    print(a)
