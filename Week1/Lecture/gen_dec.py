def my_decorator(func):
    def wrapper():
        print("called")
        func()

    return wrapper


@my_decorator
def my_function():  # result = my_decorator(my_function)  -> result()
    print("my function called")


# my_function()


def my_generator():
    print("generator called")
    input = yield 1
    print(input)
    print("1 yielded")
    yield 2
    print("2 yielded")


result = my_generator()
# value_1 = next(result)  #   result.__next__()
result.send(100)
print(value_1)
# next(result)
# next(result)
