from flask import Flask, jsonify, render_template_string
import socket, platform, os

app = Flask(__name__)

@app.route('/')
def home():
    hostname = socket.gethostname()
    os_info = platform.platform()
    loadavg = os.getloadavg()
    return render_template_string("""
    <h1>System Info Dashboard</h1>
    <p><b>Hostname:</b> {{hostname}}</p>
    <p><b>OS:</b> {{os_info}}</p>
    <p><b>Load Average:</b> {{loadavg}}</p>
    """, hostname=hostname, os_info=os_info, loadavg=loadavg)

@app.route('/healthz')
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
EOF
