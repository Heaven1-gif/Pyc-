from lupa import LuaRuntime # type: ignore
import os

lua = LuaRuntime(unpack_returned_tuples=True)

def run_lua_modules():
    base = "../lua"

    for i in range(1, 17):  
        filename = f"{base}/module{i}.lua"

        if not os.path.exists(filename):
            print(f"[Lua ERROR] Файл {filename} не найден.")
            continue

        try:
            code = open(filename, "r", encoding="utf-8").read()
            module = lua.execute(code)  
            module.run()               
        except Exception as e:
            print(f"[Lua ERROR] Ошибка в module{i}: {e}")

    print("[Lua] Все модули Pyc# успешно выполнены.")
