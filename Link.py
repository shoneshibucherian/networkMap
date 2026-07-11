from http import client
from datetime import datetime


from pymongo import MongoClient
uri="mongodb://admin:neepodapati@192.168.192.107:27017/admin"
                         
client = MongoClient(uri)
class Link:
    def __init__(self, side_a_location, side_z_location="", database_name="None", bandwidth="0", side_a_switch=None, side_a_interface=None):
        self.side_a_location = side_a_location
        self.side_z_location = side_z_location
        self.database_name = database_name
        self.side_a_switch = side_a_switch
        self.side_a_interface = side_a_interface
        #Convert 100G into bits per second and store it in the bandwidth variable, first remove the "G" from the bandwidth variable and then convert it into bits per second by multiplying it with 1000000000 and store it in the bandwidth variable   
        # bandwidth = bandwidth.replace("G", "")
        # self.bandwidth = int(float(bandwidth) * 1000000000)
        self.bandwidth=0
        self.max_utilization_incoming=0
        self.max_utilization_outgoing = 0
        self.side_a_coordinates=self.lookupCoord(side_a_location)
        self.side_z_coordinates=self.lookupCoord(side_z_location)
        

    
    def calculate_average_utilisation(self,traffic_collection, start_time=None, end_time=None):
        #This is the link class, which would contain information about the link such as the side A location, side Z location, would also methods to calculate the average and maximum utilisation of incoming and outgoing traffic for the link.
        # the average and maximum utilisation can be calculated using the incoming and outgoing traffic data for the link which is stored in the MongoDB database. This class would use aggregation queries to calculate the average and maximum utilisation for the link.
        
        #check if the db exists for the link and if it does then calculate the average and maximum utilisation for the link using the data in the collections for incoming and outgoing traffic for the link, if the db does not exist then return 0 for both average and maximum utilisation for incoming and outgoing traffic for the link
        if self.database_name not in client.list_database_names():
            print(f"Database {self.database_name} does not exist for link {self.side_a_location} to {self.side_z_location}. Returning 0 for average and maximum utilisation for incoming and outgoing traffic for the link.", flush=True)
            return 0.0
        db = client[self.database_name]
        traffic_collection = db[traffic_collection]
        # print(start_time, end_time)

        start = datetime.fromtimestamp(start_time)
        end = datetime.fromtimestamp(end_time)

        general_aggegation_query = [
            {
                '$match': {
                    'date': {
                        '$gte': start, 
                        '$lte': end
                    }
                }
            },
             {
                '$group': {
                    '_id': 0, 
                    'avg_bps': {
                        '$avg': '$bps'
                    }, 
                    'max_bps': {
                        '$max': '$bps'
                    }, 
                    'min_bps': {
                        '$min': '$bps'
                    }, 
                    'count': {
                        '$sum': 1
                    }
                }
            }, {
                '$project': {
                    '_id': 0, 
                    'avg_gbps': {
                        '$divide': [
                            '$avg_bps', 1000000000
                        ]
                    }
                }
            }
        ]
        results = traffic_collection.aggregate(general_aggegation_query)
        max_utilization = None
        for result in results:
            max_utilization = result['avg_gbps']

        if max_utilization is None:
            max_utilization = 0.0
        # print(f"Max utilization for {traffic_collection.name} traffic for link {self.side_a_location} to {self.side_z_location} is {max_utilization} Gbps", flush=True)
        
        if traffic_collection.name == "incoming":
            self.max_utilization_incoming = max_utilization
        else:
            self.max_utilization_outgoing = max_utilization
        
    

    
    def lookupCoord(self, place):
        #provides the latitude and longitude coordinates for the place
        # this is a hardcoded dictionary of the coordinates for the places in the excel file, in a real world scenario we can use a geocoding API to get the coordinates for the places
        city_coordinates = {
            "Miami": [25.629395, -80.443132],
            "Jacksonville": [30.915061, -82.069956],
            "Atlanta": [33.75, -84.39],
            "Boca Raton": [26.37, -80.13],
            "San Juan": [18.42, -66.06],
            "Panama": [8.98, -79.52],
            "Santiago": [-33.45, -70.67],  # Santiago, Chile
            "Buenos Aires": [-34.60, -58.38],
            "Porto Alegre": [-30.04, -51.21],
            "Sao Paulo": [-23.50, -46.62],
            "Fortaleza": [-3.73, -38.53],
            "Sines": [37.96, -8.86],  # Sines, Portugal
            "Sangano": [-9.53, 13.22],  # Sangano, Angola
            "Cape Town": [-33.92, 18.42],  # Cape Town, South Africa
            "Buenos Aires": [-34.60, -58.38],  # Buenos Aires, Argentina
            "Los Angeles": [34.05, -118.25],  # Los Angeles, USA
            "Chicago": [41.88, -87.63],  # Chicago, USA
            "D.C": [38.90, -77.04],  # Washington DC, USA


        }
        # check if some portion of place is in the city_coordinates dictionary and if it is then return the coordinates for that place
        for city in city_coordinates:
            if city in place:
                return city_coordinates[city]
        return "Location not found in the coordinates dictionary for the place: " + place


        

