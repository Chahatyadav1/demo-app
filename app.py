from flask import Flask
import logging
import random
import time
app=Flask(__name__)
logger = logging.getLogger(__name__)
FORMAT = '%(asctime)s %(clientip)-15s %(levelname)s %(user)-8s %(message)s'
logging.basicConfig(format=FORMAT)

@app.route("/")
def display():
    users = ["alice", "bob", "charlie", "david"]
    actions = ["login", "logout", "purchase", "search", "upload", "download"]

    while True:
        user = random.choice(users)
        action = random.choice(actions)
        status = random.choice(["SUCCESS", "FAILED"])

        if status == "SUCCESS":
            logging.info(
                f"User={user} Action={action} Status={status}"
            )
        else:
            logging.error(
                f"User={user} Action={action} Status={status}"
            )

        time.sleep(1)
if __name__ == "__main__":
    logger.info("demoapp starting on :80")
    app.run(host="0.0.0.0", port=80, debug=False)