import random
import Link
import loadMongo

db_names = loadMongo.show_db_names()
nodes = set()  # To store unique nodes
edges = set()  # To store unique edges

def create_nodes():
    # Force a sort on nodes so the output array is deterministic
    sorted_nodes = sorted(list(nodes))
    node_list = []
    for node in sorted_nodes:
        node_list.append({
            "id": node,
            "title": node,
            "color": "blue"
        })
    return node_list

def create_edges():
    edge_list = []
    
    # FIX 1: Sort the global edges set by converting frozensets to sorted tuples.
    # This ensures edges are always processed in the exact same sequence.
    def edge_sort_key(fs):
        return tuple(sorted(list(fs)))
    
    sorted_global_edges = sorted(list(edges), key=edge_sort_key)
    
    for i, edge in enumerate(sorted_global_edges):  
        # FIX 2: Convert the individual frozenset to a sorted list alphabetically.
        # This guarantees that "Miami, FL" is always index 0 and "San Juan" is index 1,
        # preventing the source and target from randomly swapping directions on restart.
        stable_edge_nodes = sorted(list(edge))
        
        edge_list.append({
            "id": "e" + str(i),
            "source": stable_edge_nodes[0],
            "target": stable_edge_nodes[1]
        })
    return edge_list    


def create_links():
    link_list = []
    global db_names
    global edges
    nodes_a = set() 
    nodes_z = set() 
    
    for db_name, link_details in db_names.items():
        nodes_a.add(link_details["Side A Location"])
        nodes_z.add(link_details["Side Z Location"])
        
        # Storing as frozenset is good for uniqueness, but we handle its sorting in create_edges()
        edges.add(frozenset([link_details["Side A Location"], link_details["Side Z Location"]]))
        
        link = Link.Link(
            side_a_location=link_details["Side A Location"],
            side_z_location=link_details["Side Z Location"],
            database_name=db_name,
            bandwidth=link_details["Bandwidth"],
            side_a_interface=link_details["side_a_interface"],
            side_a_switch=link_details["side_a_switch"]
        )
        link_list.append(link)
        
    link_to_create = nodes_z - nodes_a
    global nodes
    nodes = nodes_a.union(nodes_z)
    
    for link in link_to_create:
        link_list.append(Link.Link(
            side_a_location=link,
            database_name=link.replace(" ", "_").replace(".", "__DOT__").replace("/", "__OR__") + "_only",
            bandwidth="n/a",
            side_a_interface="n/a",
            side_a_switch="n/a"
        ))
        
    return link_list

print("Created Link objects for all the links and stored them in a list", flush=True)