# Reads the Zabix_links_list.xlsx file and produces a dictionary with each key as 
# {"link1":row1, "link2":row2, ...
import openpyxl
# file_path = 'Zabbix_Links_List_2026.xlsx'  # Update this with the actual path to your Excel file
file_path = 'Zabbix_Links_List_2026_all_info.xlsx'  # Update this with the actual path to your Excel file

def read_xlsx_to_dict():
    data_dict = {}
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook.active  # Assuming data is in the active sheet
    headers = [cell.value for cell in sheet[1]]  # Get headers from the first row
    counter = 0
    for row in sheet.iter_rows(min_row=2, values_only=True):  # Start from the second row
        link_key = f"link{counter + 1}"  # Generate link keys like "link1", "link2", etc.
        # Create a dictionary for each row and for row 8 and 7 extract only last number after the equal sign and store it as value for incoming and outgoing keys respectively
        row_dict = {headers[i]: row[i] for i in range(len(headers))}
        if row_dict['Side A Location'] is None:
            break
        if type(row_dict['Incoming Traffic (bits per second)']) == str and type(row_dict['Outgoing Traffic (bits per second)']) == str:
            row_dict['incoming'] = row_dict['Incoming Traffic (bits per second)'].split('=')[-1].strip()
            row_dict['outgoing'] = row_dict['Outgoing Traffic (bits per second)'].split('=')[-1].strip()
        else:
            row_dict['incoming'] = "n/a"
            row_dict['outgoing'] = "n/a"
        row_dict.pop('Incoming Traffic (bits per second)', None)  # Remove the original keys
        row_dict.pop('Outgoing Traffic (bits per second)', None)  # Remove the original
        data_dict[link_key] = row_dict
        counter += 1

    return data_dict

