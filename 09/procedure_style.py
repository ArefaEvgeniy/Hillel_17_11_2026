import time


def get_data():
    def get_processor_data(data):
        ...

    def get_memory_data(data):
        ...

    def get_disk_data(data):
        ...

    data = {}
    data = get_processor_data(data)
    data = get_memory_data(data)
    data = get_disk_data(data)

    return data


def process_data(data):
    ...


def print_data(data):
    ...


def main():
    while True:
        data = get_data()
        new_data = process_data(data)
        print_data(new_data)

        time.sleep(3)


if __name__ == "__main__":
    main()
