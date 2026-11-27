import schedule
from engine import main
import time

schedule.every().monday.at("08:45").do(main)


while True:
    schedule.run_pending()
    time.sleep(60 * 10)
