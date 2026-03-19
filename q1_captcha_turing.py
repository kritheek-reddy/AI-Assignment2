import random
import time

def run_captcha():
    """Simulates a simple Math and Text CAPTCHA."""
    print("--- CAPTCHA Verification ---")
    
    # Math Captcha
    num1, num2 = random.randint(1, 10), random.randint(1, 10)
    try:
        ans1 = int(input(f"Are you human? Solve: {num1} + {num2} = "))
        if ans1 != (num1 + num2):
            print("CAPTCHA Failed.")
            return False
    except ValueError:
        print("Invalid input. CAPTCHA Failed.")
        return False

    # Text Captcha
    chars = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    text_captcha = "".join(random.choice(chars) for _ in range(5))
    ans2 = input(f"Type the following characters '{text_captcha}': ")
    
    if ans2 == text_captcha:
        print("CAPTCHA Passed. Human verified.\n")
        return True
    else:
        print("CAPTCHA Failed.")
        return False

def run_turing_test_mock():
    """Mocks the interface of a Turing Test Mediator."""
    print("--- Turing Test Environment ---")
    print("You are the Interrogator. You are talking to 'Entity A'.")
    print("Type 'exit' to conclude the test.\n")
    
    while True:
        user_input = input("Interrogator: ")
        if user_input.lower() == 'exit':
            break
        
        # Simulating a very basic reflex AI response latency
        time.sleep(1) 
        
        # Simple keyword-based reflex agent mimicking an entity
        if "hello" in user_input.lower():
            print("Entity A: Hi there! How are you doing?")
        elif "human" in user_input.lower():
            print("Entity A: I am as real as you are.")
        elif "weather" in user_input.lower():
            print("Entity A: I can't look outside right now, I'm stuck at this terminal.")
        else:
            print("Entity A: That's interesting. Tell me more.")
            
    print("\nTest concluded. Is Entity A a human or a computer?")

if __name__ == "__main__":
    is_human = run_captcha()
    if is_human:
        run_turing_test_mock()
