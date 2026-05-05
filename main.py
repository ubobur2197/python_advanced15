import logging
import logging.handlers

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class LogSystem:
    def __init__(self):
        self.logger = logger

    def info(self, message):
        self.logger.info(message)

    def warning(self, message):
        self.logger.warning(message)

    def error(self, message):
        self.logger.error(message)

    def critical(self, message):
        self.logger.critical(message)

class FileHandler(logging.handlers.RotatingFileHandler):
    def __init__(self, filename, maxBytes, backupCount):
        super().__init__(filename, maxBytes=maxBytes, backupCount=backupCount)

class LogSystemManager:
    def __init__(self):
        self.log_system = LogSystem()
        self.file_handler = FileHandler('log.log', maxBytes=1024*1024*10, backupCount=5)
        self.file_handler.setLevel(logging.INFO)
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        self.file_handler.setFormatter(formatter)
        logger.addHandler(self.file_handler)

    def start(self):
        self.log_system.info('Log system started')
        try:
            while True:
                print('1. Info')
                print('2. Warning')
                print('3. Error')
                print('4. Critical')
                choice = input('Choose log level: ')
                if choice == '1':
                    message = input('Enter info message: ')
                    self.log_system.info(message)
                elif choice == '2':
                    message = input('Enter warning message: ')
                    self.log_system.warning(message)
                elif choice == '3':
                    message = input('Enter error message: ')
                    self.log_system.error(message)
                elif choice == '4':
                    message = input('Enter critical message: ')
                    self.log_system.critical(message)
                else:
                    print('Invalid choice')
        except KeyboardInterrupt:
            self.log_system.info('Log system stopped')
        finally:
            logging.shutdown()

log_system_manager = LogSystemManager()
log_system_manager.start()