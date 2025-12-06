using System;

namespace PycSharpLib
{
    public static class Bridge
    {
        public static string RunLogic()
        {
            Logic logic = new Logic();
            return logic.Process();
        }

        public static int AddNumbers(int a, int b)
        {
            Calc calc = new Calc();
            return calc.Add(a, b);
        }

        public static string GetStorageInfo()
        {
            Storage storage = new Storage();
            return storage.Data;
        }

        public static string EngineStatus()
        {
            Engine engine = new Engine();
            return engine.State;
        }
    }
}
