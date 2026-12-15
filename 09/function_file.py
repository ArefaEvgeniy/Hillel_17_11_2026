import time


def get_processor_data():
    return {"processor": 45}


def get_memory_data():
    return {"memory": 70}


def get_disk_data():
    return {"disk": 60}


def get_data():
    return {
        **get_processor_data(),
        **get_memory_data(),
        **get_disk_data()
    }


def process_data(data):
    return {
        key: value
        for key, value in data.items()
    }


def print_data(data):
    print(data)


def main():
    while True:
        print_data(process_data(get_data()))
        time.sleep(3)


if __name__ == "__main__":
    main()
