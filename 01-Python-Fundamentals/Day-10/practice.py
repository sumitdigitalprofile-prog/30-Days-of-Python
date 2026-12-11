def logger(func):
    def wrapper():
        print("Execution Started")
        func()
        print("Execution Completed")
    return wrapper


@logger
def study():
    print("Learning Python")


if __name__ == "__main__":
    study()
