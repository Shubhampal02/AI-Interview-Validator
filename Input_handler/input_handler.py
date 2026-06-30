def collect_input():
    """
    Collect user input from the terminal.
    Returns a dictionary containing:
    - domain
    - experience
    - duration
    """

    print("=" * 50)
    print(" AI Interview Topic Validator ")
    print("=" * 50)

    domain = input("Enter Domain      : ").strip()
    experience = input("Enter Experience      :").strip() #i change this 


    while True:
        try:
            duration = int(input("Duration (Minutes): ").strip())
            if duration <= 0:
                print("Duration must be greater than 0.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    return {
        "domain": domain,
        "experience": experience,
        "duration": duration
    }