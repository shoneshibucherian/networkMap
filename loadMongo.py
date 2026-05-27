from unittest import result

from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
import json
from datetime import datetime, timezone
import sys
import configparser # Import the configparser module
import os # To handle file paths
import readXLSX
import zabix_client
#i want to read from the config.ini file the mongodb uri and use it to connect to the mongodb database
config = configparser.ConfigParser()
config_file_path = os.path.join(os.path.dirname(__file__), 'config.ini') # Get the path to the config.ini file in the same directory as this script
config.read(config_file_path) # Read the config.ini file

uri = config.get('mongodb', 'uri') # Get the MongoDB URI from the config.ini file
print("the uri is ", uri, flush=True) #will print this since no exposure of credentials
                         
client = MongoClient(uri)
# Send a ping to confirm a successful connection

try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!", flush=True)
except Exception as e:
    print(e)

def load_data():
    unique_links={} # To track unique "Side A Location" - "Side Z Location" combinations
    #Create a datebase for each "links" and create two collection for each link, one for incomming and one for outgoing
    data_dict = readXLSX.read_xlsx_to_dict()
    database_names = show_db_names()
    item_ids = [
        link_data[key]
        for link_data in data_dict.values() 
        for key in ['incoming', 'outgoing'] 
        if link_data[key] != 'n/a'  # Replace 'n/a' with the actual value (e.g., None or "n/a")

    ]
    print("Item IDs to fetch from Zabbix:", item_ids)  # 👈 CRITICAL DEBUG

    all_data = zabix_client.get_latest_values(item_ids)
    # return 0
    print("Read the data from the excel file and created a dictionary with the data", flush=True)
    # for link_key, link_data in data_dict.items():
        
    #     # Insert the link data into the collection
    #     # collection name using the "Side A Location" - "Side Z Location" format and if there are more than one link with the same "Side A Location" - "Side Z Location" format then add a number at the end of the collection name to make it unique
    #     db_name = f"{link_data['Side A Location']}-{link_data['Side Z Location']}"
    #     if db_name not in unique_links:
    #         unique_links[db_name] = 1  # Mark this combination as seen
    #     else:
    #         unique_links[db_name] += 1
    #         db_name = f"{db_name}#{unique_links[db_name]}"
    #     # replace spaces with "_" and "." in the db_name
    #     db_name = db_name.replace(" ", "_")
    #     db_name = db_name.replace(".", "__DOT__")
    #     db_name = db_name.replace("/", "__OR__")
    for db_name,data in database_names.items():

        print(f"Creating database: {db_name}", flush=True)
        db_name = client[db_name]  # Create or access the database for this link

        #if the collection already has data, then drop the collection and create a new one
        # if "incoming" in db_name.list_collection_names():
        #     collection_incoming.drop()
        # if "outgoing" in db_name.list_collection_names():
        #     collection_outgoing.drop()

        collection_incoming = db_name["incoming"]  # Create or access the collection for this link
        collection_outgoing = db_name["outgoing"]  # Create or access the collection for this link
        # from zabbix client, using get_latest_values(item_id), we can get the latest values for the item_id and the return value of the get_latest_values(item_id) is list [datetime.datetime(2026, 2, 16, 16, 20, 5), bitperseconf), (datetime.datetime(2026, 2, 16, 16, 15, 5), 889307760),..] and insert it into the collection
        if data["incoming"] != "n/a" and data["outgoing"] != "n/a":
            incoming_list = all_data[data["incoming"]]
            outgoing_list = all_data[data["outgoing"]]
            # incoming_list = [{"date":entry[0].isoformat(), "bps":entry[1]} for entry in incoming_data]
            # outgoing_list = [{"date":entry[0].isoformat(), "bps":entry[1]} for entry in outgoing_data]


            try:
                collection_incoming.insert_many(incoming_list)
                collection_outgoing.insert_many(outgoing_list)
            except TypeError as e:
                print(f"Error inserting data into {db_name}: {e}", flush=True)
            # collection_incoming.insert_many(incoming_list)
            # collection_outgoing.insert_many(outgoing_list)
    

def show_db_names(detail=False):
    unique_link={} # To track unique "Side A Location" - "Side Z Location" combinations
    #Create a datebase for each "links" and create two collection for each link, one for incomming and one for outgoing
    data_dict = readXLSX.read_xlsx_to_dict()
    databases_details = {}
    print("Read the data from the excel file and created a dictionary with the data", flush=True)
    for link_key, link_data in data_dict.items():
        
        # Insert the link data into the collection
        # collection name using the "Side A Location" - "Side Z Location" format and if there are more than one link with the same "Side A Location" - "Side Z Location" format then add a number at the end of the collection name to make it unique
        db_name = f"{link_data['Side A Location']}-{link_data['Side Z Location']}"
        if db_name not in unique_link:
            unique_link[db_name] = 1  # Mark this combination as seen
        else:
            unique_link[db_name] += 1
            db_name = f"{db_name}#{unique_link[db_name]}"
        # replace spaces with "_" and "." in the db_name
        db_name = db_name.replace(" ", "_")
        db_name = db_name.replace(".", "__DOT__")
        db_name = db_name.replace("/", "__OR__")
        databases_details[db_name]= {"Side A Location": link_data['Side A Location'], "Side Z Location": link_data['Side Z Location'], "Bandwidth": link_data['Bandwidth'],"side_a_switch": link_data['Side A Switch'], "side_a_interface": link_data['Side A Interface'],"incoming": link_data['incoming'], "outgoing": link_data['outgoing']}
    return databases_details
