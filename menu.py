# i made this gemini sorry but i will make this menu myself someday but now i am super noob and i use ai code fix like this because ai code is not perfect
# other projects(like 01,02 py) is only my code
# i use ai for code and i mark the project name like 01_ai_test.py but no ai only my code is 01_test.py
# ai is good but i think not good for study
import os
import sys


def run_menu():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    all_files = os.listdir(BASE_DIR)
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
                file_path = os.path.join(BASE_DIR, selected_file)
                print(f"\n>>> run: {selected_file}")
                os.system(f'"{sys.executable}" "{file_path}"')
            else:
                print("this is not our project")
        else:
            print("please enter a valid number or 'q'.")


if __name__ == "__main__":
    run_menu()
