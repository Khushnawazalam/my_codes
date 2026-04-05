#!/usr/bin/python

from ansible.module_utils.basic import AnsibleModule


def generate_hostname(site_name, device_name):
    hostname = f"{site_name}-{device_name}"
    return hostname


def main():

    module_args = dict(
        site_name=dict(type='str', required=True),
        device_name=dict(type='str', required=True)
    )

    result = dict(
        changed=False,
        hostname=''
    )

    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    site_name = module.params['site_name']
    device_name = module.params['device_name']

    hostname = generate_hostname(site_name, device_name)

    result['hostname'] = hostname

    module.exit_json(**result)


if __name__ == '__main__':
    main()