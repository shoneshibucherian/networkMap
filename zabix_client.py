# import requests
# from zabbix_utils import ZabbixAPI
# from config import *

# class ZabbixClient:
#     def __init__(self):
#         self.auth_token = self.login()

#     def login(self):
#         api = ZabbixAPI(url=ZABBIX_URL)
#         api.login(token=ZABBIX_TOKEN)
#         return api

#     def get_latest_value(self, item_id):
#         print(self.auth_token.host.get())
#         return self.auth_token.host.get()
from zabbix_utils import ZabbixAPI
from datetime import datetime,timezone


zapi = ZabbixAPI(
    url="URL",
    
    user="Admin",
    password='PASSWORD"'
)

# zapi = ZabbixAPI(
#     url="https://almighty.ampath.net/zabbix/",
#     user="scherian",
#     password='FIUpanthers26!'
# )

import os

LAST_TS_FILE = "last_timestamp.txt"

def get_last_timestamp():
    if not os.path.exists(LAST_TS_FILE):
        return 0  # first run → pull everything
    with open(LAST_TS_FILE, "r") as f:
        return int(f.read().strip())

def save_last_timestamp(ts):
    with open(LAST_TS_FILE, "w") as f:
        f.write(str(ts))


def get_latest_values(item_ids):
    #Creates a dictionary with the item_id as the key and the value as a list of dictionaries with the timestamp and the value for that item_id.
    all_data = {item_id: [] for item_id in item_ids}

    # data = zapi.history.get(
    #     itemids=item_ids,
    #     history=3,
    #     output="extend",
    #     sortfield="clock",
    #     sortorder="DESC",
    #     limit=5400
    # )
    time_from = get_last_timestamp()

    now = datetime.now(timezone.utc)
    time_till = int(now.timestamp())
    last_timestamp = get_last_timestamp()

    data = zapi.history.get(
        itemids=item_ids,
        history=3,
        output="extend",
        sortfield="clock",
        sortorder="ASC",   # IMPORTANT: ascending for tracking
        time_from=time_from,
        time_till=time_till,
        limit=8400
    )

    print("Raw data from Zabbix:", data)  # 👈 CRITICAL DEBUG
    print("\n\n\n", flush=True)
    for entry in data:
        ts=int(entry["clock"])
        timestamp = datetime.fromtimestamp(ts)
        value = int(entry["value"])
        all_data[entry["itemid"]].append({"date": timestamp, "bps": value})
       
    save_last_timestamp( time_till)
    # print("Processed data from Zabbix:", all_data)  # 👈 CRITICAL DEBUG

    return all_data


# from zabbix_utils import ZabbixAPI

# # api = ZabbixAPI(
# #     url="192.168.137.197/zabbix",
# #     user="Admin",
# #     password="zabbix"
# # )


# from zabbix_utils import ZabbixAPI

# users = api.user.get(
#     output=['userid','name']
# )

# for user in users:
#     print(user['name'])

# api.logout()
