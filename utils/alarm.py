import time

class Alarm:

    def __init__(self, timeout = 3):
        self.timeout = timeout
        self.last_seen = 0
        self.active = False

    def update(self, person_in_zone):
        if person_in_zone:

            self.active = True
            self.last_seen = time.time()

        else:
            if time.time() - self.last_seen > self.timeout:
                self.active = False

        return self.active
