from __future__ import print_function

import sys

from os.path import expanduser, join as pjoin

import pyrax


def main():
    container_name = sys.argv[1]
    pyrax.set_setting('identity_type', 'rackspace')
    home = expanduser('~')
    pyrax.set_credential_file(pjoin(home, ".scikit_creds"), region="ORD")
    """ Creds file looks like this
    [rackspace_cloud]
    username = travis-worker
    api_key = abcd1234abcd1234etc
    """
    cf = pyrax.connect_to_cloudfiles(region="ORD")
    wheels_container = cf.get_container(container_name)
    print(wheels_container.get_metadata())
    wheels_container.set_metadata({'x-container-meta-web-listings': 'true'})
    print(wheels_container.get_metadata())


if __name__ == '__main__':
    main()
