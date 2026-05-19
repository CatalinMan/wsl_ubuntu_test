import sys

def calculate_fibonacci(n):
    """Generates a Fibonacci sequence up to n elements."""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    
    sequence = [0, 1]
    while len(sequence) < n:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence

def main():
    print("=" * 50)
    print("   🚀 WSL UBUNTU 24.04 - PYTHON CALCULATION TOOL   ")
    print("=" * 50)
    
    try:
        user_input = input("Enter the number of Fibonacci elements to generate: ")
        terms = int(user_input)
        
        if terms <= 0:
            print("❌ Please enter a positive integer greater than 0.")
            return

        print("\n⏳ Calculating sequence...")
        result = calculate_fibonacci(terms)
        
        print("\n📊 RESULT:")
        print(f"👉 {result}")
        print("=" * 50)
        print("✅ Run completed successfully inside WSL!")
        
    except ValueError:
        print("\n❌ Error: Invalid input. Please enter a valid number.")
    print("=" * 50)

if __name__ == "__main__":
    main()
