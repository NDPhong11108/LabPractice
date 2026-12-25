class PhoneStorage:
    def __init__(self, capacity, used):
        self.capacity = capacity
        self.used = used

    def delete(self, size):
        self.used = max(self.used - size, 0)

    def download(self, size):
        if size <= self.free_space():
            self.used += size
            return True
        return False

    def free_space(self):
        return self.capacity - self.used

    def clean_cache(self, percent):
        self.used = self.used * (1 - percent / 100)

    def __str__(self):
        return f"Used: {self.used:.2f}/{self.capacity} GB"


try:
    data = input().split()
    if len(data) != 5 or len(data[2].split(".")[-1]) != 1 or "." not in data[2]:
        raise ValueError
    capacity = int(data[0])
    used = int(data[1])
    percent = float(data[2])
    delete_size = int(data[3])
    download_size = int(data[4])
    if not (16 <= capacity <= 1024 and 0 <= used <= capacity
            and 0.1 <= percent <= 50.0
            and delete_size > 0 and download_size > 0):
        raise ValueError
except ValueError:
    print("Error: invalid input")
else:
    phone = PhoneStorage(capacity, used)

    phone.delete(delete_size)
    print(phone)

    if phone.download(download_size):
        print(phone)
    else:
        print(False)

    phone.clean_cache(percent)
    print(phone)
