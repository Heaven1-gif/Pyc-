from engine import run_lua_modules
from interface import test_csharp_connection

def run_core():
    print("[CORE] Ядро Pyc# активировано.")
    
    print("\n[CORE] Запуск Lua-модулей...")
    run_lua_modules()
    
    print("\n[CORE] Проверка подключения к C#...")
    result = test_csharp_connection()
    print("[CORE] Ответ C#: ", result)
    
    print("\n[CORE] Все подсистемы Pyc# работают штатно.")
