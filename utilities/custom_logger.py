import logging
import inspect

def customLogger(logLevel=logging.DEBUG):
    # Get the name of the class/method from where this method is called
    loggerName = inspect.stack()[1][3]
    '''inspect.stack()[0] = customLogger        # <-- Itt vagyunk most
inspect.stack()[1] = LoginPage           # <-- Ki hívta meg (1 szint feljebb)
inspect.stack()[2] = main() vagy teszt   # <-- Ki hívta a LoginPage-t
'''
    logger = logging.getLogger(loggerName)
    logger.setLevel(logging.DEBUG)

    # Create console handler and set level to debug
    ch = logging.StreamHandler()
    ch.setLevel(logLevel)
    #Create a file handler and set level to debug
    fileHandler = logging.FileHandler("automation.log",mode='a')
    fileHandler.setLevel(logLevel)

    # Create formatter
    formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

    # Add formatter to ch
    ch.setFormatter(formatter)
    
    # Add formatter to file handler
    fileHandler.setFormatter(formatter)

    # Always add handlers to ensure logging works
    logger.addHandler(ch)
    logger.addHandler(fileHandler)
    return logger

if __name__ == "__main__":
    log = customLogger()
    log.info("Teszt üzenet - konzolra és fájlba is!")
    log.debug("Debug üzenet")
    log.error("Hiba üzenet")
    log.warning("Figyelmeztetés üzenet")
    log.critical("Kritikus üzenet")