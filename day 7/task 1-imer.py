
import time


def timer(func):
    def wrapper():
        start = time.perf_counter()

        func()

        end = time.perf_counter()

        print("Time taken:", end - start)

    return wrapper


@timer
def hello():
    print("Hello Python!")


hello()
