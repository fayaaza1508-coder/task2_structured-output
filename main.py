import json

from generator import generate_student_profile


def main() -> None:
    request = input("Describe the student profile to create: ").strip()
    if not request:
        print("Please enter a request.")
        return

    try:
        profile = generate_student_profile(request)
        # model_dump() returns typed Python data; json.dumps prints valid JSON.
        typed_data = profile.model_dump()
        print("\nSUCCESS - VALIDATED JSON")
        print(json.dumps(typed_data, indent=4))
    except Exception as exc:
        print(f"\nFAILED SAFELY: {exc}")


if __name__ == "__main__":
    main()
