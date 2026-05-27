#removes all the databases created by loadMongo.py
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
import json
import sys
import configparser # Import the configparser module
import os # To handle file paths
import readXLSX
config = configparser.ConfigParser()
config_file_path = os.path.join(os.path.dirname(__file__), 'config.ini') # Get the path to the config.ini file in the same directory as this script
config.read(config_file_path) # Read the config.ini file

uri = config.get('mongodb', 'uri') # Get the MongoDB URI from the config.ini file
                         


uri=uri
print("the uri is ", uri, flush=True) #will print this since no exposure of credentials
client = MongoClient(uri)
# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!", flush=True)
except Exception as e:
    print(e)
# Get a list of all databases
data_dict = readXLSX.read_xlsx_to_dict()
unique_links={} 
print("Read the data from the excel file and created a dictionary with the data", flush=True)
for link_key, link_data in data_dict.items():
    
    # Insert the link data into the collection
    # collection name using the "Side A Location" - "Side Z Location" format and if there are more than one link with the same "Side A Location" - "Side Z Location" format then add a number at the end of the collection name to make it unique
    db_name = f"{link_data['Side A Location']}-{link_data['Side Z Location']}"
    if db_name not in unique_links:
        unique_links[db_name] = 1  # Mark this combination as seen
    else:
        unique_links[db_name] += 1
        db_name = f"{db_name}#{unique_links[db_name]}"
    # replace spaces with "_" and "." in the db_name
    db_name = db_name.replace(" ", "_")
    db_name = db_name.replace(".", "__DOT__")
    db_name = db_name.replace("/", "__OR__")
    print(f"Dropping database: {db_name}", flush=True)
    client.drop_database(db_name)
