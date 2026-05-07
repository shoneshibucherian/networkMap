# TODO: Make the links a global list and update the links in the global list when the average utilisation is calculated for the link in the Link class and then use the global list to get the link details in the GrafanaInterface.py file instead of creating a multiple new list of links in the GrafanaInterface.py file by calling the create_links() function in the createLink.py file which can lead to inconsistencies in the data.
from flask import Flask, jsonify,request
import json
import sys
import configparser # Import the configparser module
import os # To handle file paths
import createLink

app = Flask(__name__)

@app.route('/get_graph', methods=['GET'])
def get_graph_data():

    edge=request.args.get('edge')
    start_time=request.args.get('start_time')
    end_time=request.args.get('end_time')
    nodes = [
    { "id": "Washington, D.C.", "title": "Washington, D.C.", "color": "blue" },
    { "id": "San Juan, Puerto Rico", "title": "San Juan, Puerto Rico", "color": "blue" },
    { "id": "Miami, FL", "title": "Miami, FL", "color": "blue" },
    { "id": "Boca Raton, FL", "title": "Boca Raton, FL", "color": "blue" },
    { "id": "Buenos Aires, Argentina", "title": "Buenos Aires, Argentina", "color": "blue" },
    { "id": "Chicago, IL", "title": "Chicago, IL", "color": "blue" },
    { "id": "Panama", "title": "Panama", "color": "blue" },
    { "id": "Atlanta, GA", "title": "Atlanta, GA", "color": "blue" },
    { "id": "Cape Town, South Africa", "title": "Cape Town, South Africa", "color": "blue" },
    { "id": "Santiago, Chile", "title": "Santiago, Chile", "color": "blue" },
    { "id": "Fortaleza, Brazil", "title": "Fortaleza, Brazil", "color": "blue" },
    { "id": "Jacksonville, FL", "title": "Jacksonville, FL", "color": "blue" },
    { "id": "Sao Paulo, Brazil", "title": "Sao Paulo, Brazil", "color": "blue" },
    { "id": "Los Angeles, CA", "title": "Los Angeles, CA", "color": "blue" }
    ]
    edges = [
    { "id": "e0", "source": "Miami, FL", "target": "San Juan, Puerto Rico" },
    { "id": "e1", "source": "San Juan, Puerto Rico", "target": "Panama" },
    { "id": "e2", "source": "Santiago, Chile", "target": "Sao Paulo, Brazil" },
    { "id": "e3", "source": "Fortaleza, Brazil", "target": "Cape Town, South Africa", "mainStat": 2 },
    { "id": "e4", "source": "Miami, FL", "target": "Fortaleza, Brazil" },

    { "id": "e5", "source": "Panama", "target": "Santiago, Chile" },
    { "id": "e6", "source": "Santiago, Chile", "target": "Buenos Aires, Argentina" },
    { "id": "e7", "source": "Buenos Aires, Argentina", "target": "Sao Paulo, Brazil", "mainStat": 5 },

    { "id": "e8", "source": "Boca Raton, FL", "target": "Sao Paulo, Brazil", "mainStat": 2 },
    { "id": "e9", "source": "Miami, FL", "target": "Boca Raton, FL", "mainStat": 3 },
    { "id": "e10", "source": "Miami, FL", "target": "Jacksonville, FL", "mainStat": 2 },

    { "id": "e11", "source": "Boca Raton, FL", "target": "Atlanta, GA", "mainStat": 2 },
    { "id": "e12", "source": "Jacksonville, FL", "target": "Atlanta, GA" },

    { "id": "e13", "source": "Atlanta, GA", "target": "Washington, D.C." },
    { "id": "e14", "source": "Atlanta, GA", "target": "Chicago, IL" },
    { "id": "e15", "source": "Atlanta, GA", "target": "Los Angeles, CA" },

    { "id": "e16", "source": "Fortaleza, Brazil", "target": "Sao Paulo, Brazil" }
    ]
        
    if int(edge)==1:
        # edges = createLink.get_edges(edge)
        # print("edges")
        # print(edges)
    
       
    
        unique_links=processed_links(start_time, end_time)
        for row in edges:
            link_source=row["source"].replace(' ', '_').replace('.', '__DOT__').replace('/', '__OR__')
            link_target=row["target"].replace(' ', '_').replace('.', '__DOT__').replace('/', '__OR__')
     
            # print(link_source+"-"+link_target)
            # print((link_source+"-"+link_target) in unique_links)
            if (link_source+"-"+link_target) in unique_links:
                row["details"]= unique_links[link_source+"-"+link_target]["details"]
                row["thickness"]=unique_links[link_source+"-"+link_target]["link_count"]
                row["mianstat"]="in"+str(unique_links[link_source+"-"+link_target]["avg_utilization_outgoing"])+","+"out"+str(unique_links[link_source+"-"+link_target]["avg_utilization_outgoing"])

                if unique_links[link_source+"-"+link_target]["avg_utilization_outgoing"]==0:
                    row["color"]="red"
                else:
                    row["color"]="green"
           
            if (link_target+"-"+link_source) in unique_links:
                row["details"]= unique_links[link_target+"-"+link_source]["details"]
                row["thickness"]=unique_links[link_target+"-"+link_source]["link_count"]
                row["mianstat"]="in"+str(unique_links[link_target+"-"+link_source]["avg_utilization_outgoing"])+","+"out"+str(unique_links[link_target+"-"+link_source]["avg_utilization_outgoing"])
                if unique_links[link_target+"-"+link_source]["avg_utilization_outgoing"]==0:
                    
                    row["color"]="red"
                else:
                    row["color"]="green"
            # print(row)
            

            # if db_name not in unique_link:
            #     unique_link[db_name] = 1  # Mark this combination as seen
            # else:
            #     unique_link[db_name] += 1
            #     db_name = f"{db_name}#{unique_link[db_name]}"
            # replace spaces with "_" and "." in the db_name

            # if +row["target"]
        # print(edges)

        return jsonify(edges)


    return jsonify(nodes)





def processed_links(start_time, end_time):
    print(start_time, end_time)
    link_data=[]
    links_list = createLink.create_links()
    if len(links_list)==0:
        return jsonify({"error": "Missing 'link_list' query parameter "}), 400
        
    uniqe_links={} # To track unique "Side A Location" - "Side Z Location" combinations
    for link in links_list:
        link.calculate_average_utilisation("incoming", int(start_time)/1000, int(end_time)/1000)
        link.calculate_average_utilisation("outgoing", int(start_time)/1000, int(end_time)/1000)
        if "#" in link.database_name:
            base_name = link.database_name.split("#")[0]
            # print("base_name", link.database_name, flush=True)
        else:
            base_name = link.database_name
        
        if base_name not in uniqe_links:
            uniqe_links[base_name]={
                    "locationA": link.side_a_location,
                    "geojson": {
                        "type": "Point",
                        "coordinates": [
                            link.side_a_coordinates[1],
                            link.side_a_coordinates[0]
                        ]
                    },
                    "locationB": [link.side_a_location,link.side_z_location],
                    "avg_utilization_incoming": link.max_utilization_incoming,
                    "avg_utilization_outgoing": link.max_utilization_outgoing,
                    "link_count": 0,
                    "links_bandwidth": {},
                    "links_incoming": {},
                    "links_outgoing": {},
                    "details": {},

                    "edgeId": link.database_name,
                    
                    # "bandwidth": link.bandwidth
                }
        
    
    
        
        uniqe_links[base_name]["link_count"] += 1
        # print("base_name", link.database_name,"base_name",base_name, "count",uniqe_links[base_name]["link_count"], flush=True)
        uniqe_links[base_name]["links_bandwidth"][link.database_name] = {"bandwidth":link.bandwidth,"switch": link.side_a_switch,"interface": link.side_a_interface }  # Mark this combination as seen
        uniqe_links[base_name]["links_incoming"][link.database_name] = {"avg_utilization_incoming":link.max_utilization_incoming,"switch": link.side_a_switch,"interface": link.side_a_interface }
        uniqe_links[base_name]["links_outgoing"][link.database_name] = {"avg_utilization_outgoing":link.max_utilization_outgoing,"switch": link.side_a_switch,"interface": link.side_a_interface }


    for base_name in uniqe_links:
        if len(uniqe_links[base_name]["links_bandwidth"])>=1:
            # total_bandwidth = sum([ database_name["bandwidth"] for database_name in uniqe_links[base_name]["links_bandwidth"].values()])
            avg_utilization_incoming = (sum([ database_name["avg_utilization_incoming"] for database_name in uniqe_links[base_name]["links_incoming"].values()]))
            avg_utilization_outgoing = (sum([ database_name["avg_utilization_outgoing"] for database_name in uniqe_links[base_name]["links_outgoing"].values()]))
            uniqe_links[base_name]["details"]["total_bandwidth"] ={str(database_name["switch"])+str(database_name["interface"]):database_name["bandwidth"] for database_name in uniqe_links[base_name]["links_bandwidth"].values()}
            uniqe_links[base_name]["details"]["avg_utilization_incoming"] = { str(database_name["switch"])+str(database_name["interface"]):database_name["avg_utilization_incoming"] for database_name in uniqe_links[base_name]["links_incoming"].values()}
            uniqe_links[base_name]["details"]["avg_utilization_outgoing"] = { str(database_name["switch"])+str(database_name["interface"]):database_name["avg_utilization_outgoing"] for database_name in uniqe_links[base_name]["links_outgoing"].values()}
            uniqe_links[base_name]["avg_utilization_incoming"] = avg_utilization_incoming
            uniqe_links[base_name]["avg_utilization_outgoing"] = avg_utilization_outgoing
            link_data.append(uniqe_links[base_name]["links_bandwidth"])
    return uniqe_links
    

    # print("unique_links", uniqe_links, flush=True)




@app.route('/get_link_data', methods=['GET'])
def get_link_data():
    # Get the link name from the query parameters
    start_time = request.args.get('start_time')
    end_time = request.args.get('end_time')
    uniqe_links=processed_links(start_time, end_time)
    final_links_data = []
    for base_name in uniqe_links:
        #format the details field
        # print(uniqe_links[base_name])

        # uniqe_links[base_name]["details"]=json.dumps(uniqe_links[base_name]["details"],indent=4)
        final_links_data.append(uniqe_links[base_name])
    return jsonify(final_links_data)
    

        
                    

    

    
    # Replace spaces with underscores and handle special characters in the link name to match the database naming convention
    for link in links_list:
        link.calculate_average_utilisation("incoming", start_time, end_time)
        link.calculate_average_utilisation("outgoing", start_time, end_time)
        row = {
    "locationA": link.side_a_location,
    "geojson": {
        "type": "Point",
        "coordinates": [
            link.side_a_coordinates[1],
            link.side_a_coordinates[0]
        ]
    },
    "locationB": [link.side_a_location,link.side_a_coordinates, link.side_z_coordinates,link.side_z_location],
    "avg_utilization_incoming": link.max_utilization_incoming,
    "avg_utilization_outgoing": link.max_utilization_outgoing,
    "edgeId": link.database_name,
    "bandwidth": link.bandwidth
}
        link_data.append(row)
    
    return jsonify(link_data)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
