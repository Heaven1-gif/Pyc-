namespace PycSharpLib
{
    public class Engine
    {
        public string State = "Движок Pyc# активен.";

        public void Restart()
        {
            State = "Движок был restarted.";
        }
    }
}
