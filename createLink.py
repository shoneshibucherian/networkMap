#creates all the links by first reading the excel file, this assumes that the loadMongo.py has already been run and the databases for each link have already been created and the data has been inserted into the collections for each link, then it creates a Link object for each link and stores it in a list of Link objects, then it calculates the average and maximum utilisation for each link using the data in the collections for each link and stores it in the Link object.
import random

import Link
import loadMongo

def create_links():
    link_list = []
    db_names=loadMongo.show_db_names()
    for db_name, link_details in db_names.items():
        # Create a Link object for each link and store it in the list
        link = Link.Link(
            side_a_location=link_details["Side A Location"],
            side_z_location=link_details["Side Z Location"],
            database_name=db_name,
            bandwidth=link_details["Bandwidth"],
            side_a_interface=link_details["side_a_interface"],
            side_a_switch=link_details["side_a_switch"]
        )
        link_list.append(link)
    #TODO: Below nodes are temporary workaround , to get the graph running.
    # The solution is to create a  link in the below formate for all the nodes before creating actual links
    #add randome character at the end of the database name for some of the links to create multiple links with the same side A location and side Z location but different database names to test the functionality of the code that handles multiple links with the same side A location and side Z location in GrafanaInterface.py
    link_list.append(Link.Link(
            side_a_location="Los Angeles, CA",
            database_name="Los_Angeles"+"_CA"
        ))

    link_list.append(Link.Link(
            side_a_location="Washington, D.C.",
            database_name="McLean_VA-Washington_DC_"


    ))
    
    link_list.append(Link.Link(
            side_a_location="Chicago, IL",
            database_name="Chicago_IL"
        ))
    
    link_list.append((Link.Link(
            side_a_location="Cape Town, South Africa",
            database_name="cape"
        )))

    link_list.append((Link.Link(
            side_a_location="Sao Paulo, Brazil",
            database_name="sao"
    )))

    link_list.append((Link.Link(
            side_a_location="San Juan, Puerto Rico",
            database_name="Juan"
    )))

    link_list.append((Link.Link(
            side_a_location="Panama",
            database_name="panama"
    )))
    return link_list

print("Created Link objects for all the links and stored them in a list", flush=True)
#for debugging purposes, print the max utilisation for incoming and outgoing traffic for each link along with the side A location, side Z location, bandwidth, database name, switch name and interface name for each link
# for link in link_list:
#     print("max utilisation for incoming traffic:", link.max_utilization_incoming,"FOR ", link.side_a_location, "to", link.side_z_location,"WITH capacity", link.bandwidth,"in database", link.database_name, "on switch", link.side_a_switch, "and interface", link.side_a_interface,"location", link.side_a_coordinatess, flush=True)
#     print("max utilisation for outgoing traffic:", link.max_utilization_outgoing, "FOR ", link.side_a_location, "to", link.side_z_location, "WITH capacity", link.bandwidth, "in database", link.database_name, "on switch", link.side_a_switch, "location", link.side_z_coordinates, flush=True)
#     print("\n\n")

