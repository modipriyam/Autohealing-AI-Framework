# utils/logger.py
def log_test_step(test_name, message, status="INFO", extra=None):
    print(f"[{status}] [{test_name}] {message}")
    if extra:
        print(f"       Extra: {extra}")
