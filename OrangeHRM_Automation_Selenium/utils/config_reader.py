import configparser
from pathlib import Path

CONFIG_FILE_PATH = Path(__file__).resolve().parent.parent / "config" / "config.ini"

class ConfigReader:

    def __init__(self, config_file_path = CONFIG_FILE_PATH):
        self.config_obj = configparser.ConfigParser()
        if not self.config_obj.read(config_file_path):
            raise FileNotFoundError("Config file not found in the path:",config_file_path)

    def get(self,section,key):
        return self.config_obj.get(section,key)

    def get_int(self,section,key):
        return self.config_obj.getint(section,key)

    def get_bool(self,section,key):
        return self.config_obj.getboolean(section,key)


