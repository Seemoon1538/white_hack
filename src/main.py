import argparse
import yaml
from datetime import datetime
from .ddos_attack import DDoSAttack
from .sql_injection import SQLInjection
from .logger import Logger
from .ethics_checker import EthicsChecker

def load_config(file_path):
    with open(file_path, 'r') as f:
        return yaml.safe_load(f)

def main():
    parser = argparse.ArgumentParser(description="PenTestAI: Ethical Security Testing Tool")
    parser.add_argument("domain", help="Target domain (e.g., example.com)")
    parser.add_argument("attack_type", choices=["ddos", "sql"], help="Type of attack: ddos or sql")
    parser.add_argument("--intensity", type=int, default=50, help="DDoS intensity (1-100%)")
    parser.add_argument("--duration", type=int, default=60, help="Attack duration in seconds")
    parser.add_argument("--stop", action="store_true", help="Stop the current attack")
    
    args = parser.parse_args()

    # Загрузка конфигураций
    ethics_config = load_config("config/ethics_config.yaml")
    attack_config = load_config("config/attack_config.yaml")
    
    # Инициализация логгера
    logger = Logger("logs/pentestai.log")
    
    # Проверка этических ограничений
    checker = EthicsChecker(ethics_config, logger)
    if not checker.is_allowed(args.domain, args.attack_type, args.intensity, args.duration):
        logger.log_error(f"Attack on {args.domain} blocked by ethics checker")
        return

    if args.stop:
        logger.log_info(f"Stopping attack on {args.domain}")
        # Здесь можно добавить логику остановки (например, сигнал для потоков)
        return

    if args.attack_type == "ddos":
        attack = DDoSAttack(args.domain, args.intensity, args.duration, attack_config["ddos"], logger)
        attack.start()
    elif args.attack_type == "sql":
        attack = SQLInjection(args.domain, attack_config["sql_injection"], logger)
        result = attack.start()
        if result:
            logger.log_info(f"SQL Injection successful. Secret phrase: {result}")
            print(f"Secret phrase: {result}")
        else:
            logger.log_error("SQL Injection failed")

if __name__ == "__main__":
    main()