from flask import Flask
from serialDetect import BuildLightUSB

app = Flask(__name__)

b = BuildLightUSB()

@app.route("/<string:target>/<string:update>", methods =['POST'])
def hello(target, update):
    b.update(target,update)
    return "Project " + target + " Updated to " + update

if __name__ == "__main__":
    app.run()