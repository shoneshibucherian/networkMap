#!/bin/bash

# 1. Navigate to the directory where loadMongo.py is located
cd /home/users/scherian/network_map

# 2. Execute the python command
# (Replace /usr/bin/python3 with your virtual environment path if applicable, 
# e.g., /absolute/path/to/venv/bin/python)
/home/users/scherian/network_map/.env/bin/python -c "import loadMongo; loadMongo.load_data()"