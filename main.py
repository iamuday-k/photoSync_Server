from flask import Flask, jsonify
import os
import time

app = Flask(__name__)


@app.route("/", methods=["GET"])
def create_file():
    try:
        directory = "/home/files"
        os.makedirs(directory, exist_ok=True)  # ensure folder exists

        file_path = os.path.join(directory, f"created_{int(time.time())}.txt")
        with open(file_path, "w") as f:
            f.write("Hello from React Native!")

        print(f"File created at: {file_path}")
        return jsonify({"success": True, "message": "File Created"})

    except Exception as e:
        print("File creation failed:", e)
        return jsonify({"success": False, "message": "File creation failed"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)

#sudo docker run -d -p 8000:8000 -v .:/app storage_server
