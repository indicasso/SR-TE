from flask import Flask, jsonify, render_template
from application import NetworkTopo

app = Flask(__name__)

@app.get("/")
def index():
    return render_template("topology.html")

@app.get("/api/topology")
def topology():
    topo = NetworkTopo()

    nodes = []
    for name in topo.nodes():
        if name.startswith("lap_"):
            group = "host"
        elif name.startswith("ce_"):
            group = "customer"
        elif name.startswith("pe"):
            group = "edge"
        else:
            group = "core"

        nodes.append({"id": name, "label": name, "group": group})

    edges = [
        {"from": a, "to": b}
        for a, b in topo.links()
    ]

    return jsonify({"nodes": nodes, "edges": edges})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)