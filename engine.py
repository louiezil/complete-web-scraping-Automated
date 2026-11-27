import logging
from utils.web_scrapper import scrapping
from utils.excel import excel
from utils.email_bot import mailing
from logs import loggings
from dotenv import load_dotenv


def main():
    load_dotenv()
    loggings()
    scrap = scrapping()
    if not scrap:
        logging.error("web scrapping returned None...")
        return None

    path, file_name = excel(scrap)
    if not path or not file_name:
        logging.error("excel returned None")
        return None
    mail = mailing(path, file_name)
    if not mail:
        logging.error("mail had a False return")
        return None
    logging.info("automation Completed...")


if __name__ == "__main__":
    main()
