import subprocess
from utils import speak, listen
from fixer import fix_assertions

last_output = ""

def run_tests():
    global last_output
    result = subprocess.run(["pytest"], capture_output=True, text=True)

    last_output = result.stdout + result.stderr

    print("\n===== PYTEST OUTPUT =====")
    print(last_output)
    print("========================\n")

    # save logs
    with open("logs.txt", "w") as f:
        f.write(last_output)

    return result.returncode


def explain_error():
    global last_output

    if not last_output:
        return "No test output found."

    if "failed" in last_output.lower():
        return "Some tests failed due to incorrect expected values or logic."

    return "No major issues detected."


def main():
    speak("Enhanced Dev Assistant started")

    while True:
        command = listen()

        if "run test" in command:
            code = run_tests()
            if code == 0:
                speak("All tests passed")
            else:
                speak("Tests failed")

        elif "why failed" in command:
            speak(explain_error())

        elif "fix it" in command:
            result = fix_assertions("test_sample.py")
            speak(result)

        elif "show logs" in command:
            with open("logs.txt") as f:
                print(f.read())

        elif "exit" in command:
            speak("Goodbye")
            break


if __name__ == "__main__":
    main()