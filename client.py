import argparse
import json

from flask import Flask, render_template
from multivisor.multivisor import Multivisor
from types import SimpleNamespace
from gevent import monkey, sleep
monkey.patch_all()


options = SimpleNamespace(config_file="./multivisor.conf")
mvisor = Multivisor(options)

app = Flask(__name__, static_url_path='/static')


@app.route("/")
def hello_world():
    # print(mvisor.supervisors)
    # supervisors = mvisor.supervisors
    supervisors = []
    processes = []
    mvisor.refresh()
    for k, v in mvisor.supervisors.items():
        supervisors.append({'name': k})
    for k, v in mvisor.processes.items():
        processes.append(v)
    print(json.dumps(processes))
    return render_template("index.html", supervisors=supervisors, processes=processes)
