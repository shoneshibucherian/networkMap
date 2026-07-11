
from zabbix_utils import ZabbixAPI
from datetime import datetime,timezone
import configparser
# import zabbix url from config.ini file
import os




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
    config = configparser.ConfigParser()
    config_file_path = os.path.join(os.path.dirname(__file__), 'config.ini') # Get the path to the config.ini file in the same directory as this script
    config.read(config_file_path) # Read the config.ini file

    url = config.get('zabbix', 'url') # Get the Zabbix URL from the config.ini file
    user = config.get('zabbix', 'user') # Get the Zabbix username from the config.ini file
    password = config.get('zabbix', 'password') # Get the Zabbix password from the config.ini file

    # zapi = ZabbixAPI(
    # # url="http://149.165.175.11/zabbix/",
    # url="http://192.168.192.107/zabbix/",

    # user="Admin",
    # password='MalayaleePuliAda123"'
    # )
    zapi = ZabbixAPI(url="https://almighty.ampath.net/zabbix/")
    zapi.login(token="b56e57ed5c5ab6a44cde3a7aced0947dc7bcf96976c74a8b5e6888059f8d3379")
    
    # zapi = ZabbixAPI(url="http://192.168.192.107/zabbix/")
    # zapi.login(token="8d1eed45052963c8b4bcad48c834ca931a38b5f1cb4c79d20dfe04e55e45901a")
    
    # zapi = ZabbixAPI(
    #     url="https://almighty.ampath.net/zabbix/",
        # user="scherian",
        # password='FIUpanthers26!'
    # )

    # zapi = ZabbixAPI(
    # url=url,
    # user=user,
    # password=password
    # )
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

    # print("Raw data from Zabbix:", data)  # 👈 CRITICAL DEBUG
    # print("\n\n\n", flush=True)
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
