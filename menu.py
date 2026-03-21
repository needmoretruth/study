# i made this gemini sorry but i want i made menu future but now i am super noob i fix some this
import os
import sys


def run_menu():
    all_files = os.listdir("./")
    current_file = os.path.basename(__file__)

    study_files = [f for f in all_files if f.endswith(".py") and f != current_file]
    study_files.sort()

    while True:
        print("\n--- ✨ needmoretruth study ---")
        for i, file_name in enumerate(study_files):
            print(f"{i + 1}. {file_name.replace('.py', '')}")

        print("q. quit")
        print("------------------------------")

        choice = input("select number (or 'q'): ").strip()

        if choice.lower() == "q":
            print("byebye")
            break

        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(study_files):
                selected_file = study_files[idx]
                print(f"\n>>> run: {selected_file}")
                os.system(f'"{sys.executable}" {selected_file}')
            else:
                print("this is not our project")
        else:
            print("please enter a valid number or 'q'.")


if __name__ == "__main__":
    run_menu()
