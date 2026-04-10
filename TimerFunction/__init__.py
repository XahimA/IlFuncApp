import datetime
import logging

def main(mytimer):
    utc_timestamp = datetime.datetime.utcnow().replace(
        tzinfo=datetime.timezone.utc).isoformat()

    logging.info(f"Timer trigger function ran at {utc_timestamp}")