import xml.etree.ElementTree as ET
import json

def xml_to_dict(filename):
    try:
        tree = ET.parse(filename).getroot()
        data = {e.tag: e.text for e in root}
        return data
    except FileNotFoundError:
        print(f"Error: File not found: {filename}")
        return None
    except ET.ParseError as e:
        print(f"Error parsing XML: {e}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None

xml_file = "intfconfig_data.xml"
data = xml_to_dict(xml_file)

if data:
    print(json.dumps(data, indent=2))