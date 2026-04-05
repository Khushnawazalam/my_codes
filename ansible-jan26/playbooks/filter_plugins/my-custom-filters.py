import io
import csv

class FilterModule(object):
    """Custom hostname filters"""

    def filters(self):
        return {
            'generate_hostname': self.generate_hostname,
            'interfaces_to_csv': self.interfaces_to_csv
        }

    def generate_hostname(self, device_name, site_name):
        """
        Combines site name and device name to create hostname
        Example: del + sw01 -> del-sw01
        """
        hostname = f"{site_name}-{device_name}"
        return hostname
    def interfaces_to_csv(self, interfaces):

        output = io.StringIO()

        fieldnames = ["INTERFACE", "IP_ADDRESS", "STATUS", "PROTO"]

        writer = csv.DictWriter(output, fieldnames=fieldnames)

        writer.writeheader()

        for intf in interfaces:
            writer.writerow(intf)

        return output.getvalue()