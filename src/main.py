from datetime import datetime


def hello_world():
    print("Hello, World!")


def print_current_time():
    print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))


if __name__ == "__main__":
    hello_world()
    print_current_time()
