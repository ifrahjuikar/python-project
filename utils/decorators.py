import functools


# A simple decorator that prints a message before and after a function runs.
# Used as @log on manager methods.
def log(func):

    @functools.wraps(func)
    def wrapper(*args, **kwargs):

        print(f"[LOG] Running -> {func.__name__}")

        result = func(*args, **kwargs)

        print(f"[LOG] Done    -> {func.__name__}")

        return result

    return wrapper

# @log
# def task():
#     print(9+100)

# task()
