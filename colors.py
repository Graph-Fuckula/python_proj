class Color:
  RED = "\033[31m"
  GREEN = "\033[32m"
  YELLOW = "\033[33m"
  BLUE = "\033[34m"
  MAGENTA = "\033[35m"
  CYAN = "\033[36m"
  BOLD = "\033[1m"
  RESET = "\033[0m"


print(f"Статус задачи: {Color.GREEN}Успешно{Color.RESET}")
print(f"{Color.BOLD}{Color.RED}Внимание:{Color.RESET} проверьте настройки.")
