from abc import ABC, abstractmethod

class Logger(ABC):
    def __init__(self, level):
        self.level = level
        self.next_logger = None
    
    def set_next(self, next_logger):
        self.next_logger = next_logger
        return next_logger
    
    def log_message(self, level, message):
        if self.level <= level:
            self.write(message)
        
        if self.next_logger is not None:
            self.next_logger.log_message(level, message)
    
    @abstractmethod
    def write(self, message):
        pass

class ConsoleLogger(Logger):
    def __init__(self, level):
        super().__init__(level)
    
    def write(self, message):
        print(f"Консоль: {message}")

class FileLogger(Logger):
    def __init__(self, level):
        super().__init__(level)
    
    def write(self, message):
        print(f"Файл: {message}")

class ErrorLogger(Logger):
    def __init__(self, level):
        super().__init__(level)
    
    def write(self, message):
        print(f"Ошибка: {message}")

class LogLevel:
    INFO = 1
    DEBUG = 2
    ERROR = 3