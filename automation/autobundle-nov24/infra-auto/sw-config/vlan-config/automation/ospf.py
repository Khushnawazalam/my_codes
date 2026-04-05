import openpyxl
from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoTimeoutException, NetmikoAuthenticationException
import time
import logging
import getpass
import os # To check for template file existence

# --- Configuration ---
EXCEL_INPUT_FILE = '/home/devnet/Downloads/devices.xlsx'
EXCEL_OUTPUT_FILE = 'ospfv3_neighbor_summary.xlsx'
COMMAND_TO_RUN = "show ospfv3 vrf management neighbor"
TEXTFSM_TEMPLATE_FILE = 'cisco_ios_show_ospfv3_vrf_management_neighbor.textfsm'

# --- Logging Setup ---
# This will log events to a file for better debugging and record-keeping
logging.basicConfig(filename='netmiko_script.log',
                    level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')

def read_devices_from_excel(excel_file):
    """
    Reads device connection details (IP, device_type, optional secret) from an Excel file.
    Assumes the first row is a header.
    """
    devices = []
    try:
        workbook = openpyxl.load_workbook(excel_file)
        sheet = workbook.active
        # Assuming header is in the first row, start from the second
        for row_index, row in enumerate(sheet.iter_rows(min_row=2, values_only=True), start=2):
            # Skip empty rows based on IP address (first column)
            if row[0] is None: 
                continue
            
            device_info = {
                'host': row[0],         # Column A (0-indexed 0)
                'device_type': row[1],  # Column B (0-indexed 1)
            }
            # Add optional enable_secret if present in Column C (0-indexed 2)
            if row[2]: 
                device_info['secret'] = row[2]
            
            devices.append(device_info)
            logging.info(f"Read device from Excel: {device_info['host']}")

    except FileNotFoundError:
        logging.error(f"Error: Excel file '{excel_file}' not found.")
        print(f"Error: Excel file '{excel_file}' not found. Please ensure it's in the same directory or provide the full path.")
        return None
    except Exception as e:
        logging.error(f"Error reading Excel file: {e}")
        print(f"Error reading Excel file: {e}")
        return None
    return devices

def check_ospfv3_neighbor(device, command, username, password, template_file):
    """
    Connects to a device, executes the command, and returns the parsed output.
    Returns a list of dictionaries (parsed data) or None on error/no data.
    """
    host = device['host']
    logging.info(f"Attempting to connect to {host}...")
    
    # Ensure TextFSM template exists before attempting connection
    if not os.path.exists(template_file):
        logging.error(f"TextFSM template '{template_file}' not found for {host}. Skipping device.")
        print(f"Error: TextFSM template '{template_file}' not found. Please create it in the script's directory.")
        return None 

    try:
        # Create a copy of the device dict and add username/password for Netmiko
        device_params = device.copy()
        device_params['username'] = username
        device_params['password'] = password

        # Use a context manager to ensure the connection is closed
        with ConnectHandler(**device_params) as net_connect:
            logging.info(f"Successfully connected to {host}.")
            print(f"\n--- Connecting to {host} ({device_params['device_type']}) ---")
            
            # Send the command and parse with TextFSM
            # Netmiko will automatically look for the template in the current directory
            # or in paths specified by NETMIKO_TEXTFSM environment variable.
            parsed_output = net_connect.send_command(
                command, 
                use_textfsm=True, 
                strip_prompt=True, 
                strip_command=True
            )
            
            logging.info(f"Command '{command}' executed and parsed on {host}.")
            # parsed_output will be a list of dictionaries if successful
            # Example: [{'NEIGHBOR_ID': '19.3.2.1', 'STATE': 'FULL/BDR', 'INTERFACE': 'GigabitEthernet0/0/0/20.10', 'UPTIME': '1y11w'}]
            
            return parsed_output

    except NetmikoAuthenticationException:
        logging.error(f"Authentication failed for {host}. Check username/password/secret.")
        print(f"Authentication failed for {host}. Check username/password/secret.")
    except NetmikoTimeoutException:
        logging.error(f"Timeout connecting to {host}. Device might be unreachable or SSH is not enabled/firewalled.")
        print(f"Timeout connecting to {host}. Device might be unreachable or SSH is not enabled/firewalled.")
    except Exception as e:
        logging.error(f"An unexpected error occurred while connecting to {host}: {e}")
        print(f"An unexpected error occurred while connecting to {host}: {e}")
    
    return None # Return None on any error (authentication, timeout, general exception)

def main():
    """
    Main function to orchestrate reading devices, getting credentials, and checking OSPFv3 neighbors.
    """
    all_ospf_data = [] # This list will store all extracted OSPF neighbor data from all devices
    
    devices_to_process = read_devices_from_excel(EXCEL_INPUT_FILE)

    if not devices_to_process:
        print("No devices to process or error reading Excel input file. Exiting.")
        return

    # Prompt for credentials once at the start
    ssh_username = input("Enter SSH Username: ")
    ssh_password = getpass.getpass("Enter SSH Password: ") # getpass hides input for security

    for device in devices_to_process:
        host = device['host']
        parsed_data = check_ospfv3_neighbor(
            device, 
            COMMAND_TO_RUN, 
            ssh_username, 
            ssh_password,
            TEXTFSM_TEMPLATE_FILE
        )
        
        if parsed_data:
            if isinstance(parsed_data, list) and parsed_data: # Check if it's a non-empty list of parsed data
                for neighbor_record in parsed_data:
                    # Add the device's hostname to each neighbor record for context
                    neighbor_record['DEVICE_NAME'] = host 
                    all_ospf_data.append(neighbor_record)
            else:
                logging.warning(f"No OSPFv3 neighbor data parsed for {host} or unexpected format.")
                print(f"No OSPFv3 neighbor data found or parsed for {host}.")
        else:
            logging.warning(f"Failed to retrieve or parse OSPFv3 neighbor data for {host}.")

        time.sleep(1) # Optional: Add a small delay between devices to avoid overwhelming them

    # --- Write all collected OSPFv3 neighbor data to a new Excel file ---
    if all_ospf_data:
        try:
            workbook = openpyxl.Workbook()
            sheet = workbook.active
            sheet.title = "OSPFv3 Neighbors" # Set sheet title

            # Determine header row from the keys of the first data dictionary
            # We explicitly put 'DEVICE_NAME' first, then the rest of the keys
            headers = ['DEVICE_NAME'] + [key for key in all_ospf_data[0].keys() if key != 'DEVICE_NAME']
            sheet.append(headers) # Write header row to Excel

            # Write data rows
            for row_data in all_ospf_data:
                # Get values in the correct order based on headers
                row_to_write = [row_data.get(header, '') for header in headers]
                sheet.append(row_to_write)
            
            workbook.save(EXCEL_OUTPUT_FILE)
            print(f"\nOSPFv3 neighbor summary saved to '{EXCEL_OUTPUT_FILE}'")
            logging.info(f"OSPFv3 neighbor summary saved to '{EXCEL_OUTPUT_FILE}'")
        except Exception as e:
            logging.error(f"Error writing OSPFv3 summary to Excel: {e}")
            print(f"Error writing OSPFv3 summary to Excel: {e}")
    else:
        print("\nNo OSPFv3 neighbor data collected across all devices to write to Excel.")
        logging.info("No OSPFv3 neighbor data collected to write to Excel.")

if __name__ == "__main__":
    main()

