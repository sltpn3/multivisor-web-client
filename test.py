import argparse
import json
from multivisor.multivisor import Multivisor



if __name__ == '__main__':

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--bind", help="[host][:port] (default: *:22000)", default="*:22000"
    )
    parser.add_argument(
        "-c",
        "--config",
        help="configuration file",
        dest="config_file",
        default="/etc/multivisor.conf",
    )

    options = parser.parse_args()
    mvisor = Multivisor(options)
    mvisor.refresh()
    print(mvisor.processes)

    # print(mvisor.config_file_content)
    print(json.dumps(mvisor.supervisors))
