from locust import HttpUser, between

from config import *
from tasks import InventoryTask


class InventoryUser(HttpUser):

    host = HOST

    wait_time = between(
        WAIT_TIME_MIN,
        WAIT_TIME_MAX
    )

    tasks = [InventoryTask]