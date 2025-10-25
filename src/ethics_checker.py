from datetime import datetime
from src.logger import Logger

class EthicsChecker:
    def __init__(self, config, logger: Logger):
        self.config = config
        self.logger = logger
    
    def is_allowed(self, domain, attack_type, intensity, duration):
        # Проверка домена
        if domain not in self.config["allowed_domains"]:
            self.logger.log_error(f"Domain {domain} not in allowed list")
            return False
        
        # Проверка времени
        current_time = datetime.now()
        start_time = datetime.strptime(self.config["allowed_time_window"]["start"], "%Y-%m-%d %H:%M:%S")
        end_time = datetime.strptime(self.config["allowed_time_window"]["end"], "%Y-%m-%d %H:%M:%S")
        if not (start_time <= current_time <= end_time):
            self.logger.log_error(f"Attack outside allowed time window")
            return False
        
        # Проверка интенсивности и длительности
        if intensity > self.config["max_ddos_intensity"]:
            self.logger.log_error(f"DDoS intensity {intensity}% exceeds maximum {self.config['max_ddos_intensity']}%")
            return False
        if duration > self.config["max_attack_duration"]:
            self.logger.log_error(f"Attack duration {duration}s exceeds maximum {self.config['max_attack_duration']}s")
            return False
        
        return True