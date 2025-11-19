# Omar Barakat
# Individual Assignment 5

# Function to get 3 test scores and calculate the average
def get_average():
    # Ask user for 3 test scores
    test1 = float(input("Enter score for test 1: "))
    test2 = float(input("Enter score for test 2: "))
    test3 = float(input("Enter score for test 3: "))

    # Get the average
    average = (test1 + test2 + test3) / 3

    # Return the average back to main
    return average

# Function to check the average and print a message
def check_average(avg):
    # Check the average and print message
    if avg > 95:
        print(f"Congratulations! You did great! Your average is {avg:.2f}")
    elif avg >= 85 and avg <= 95:
        print(f"You did great, but did not reach the Top High. Your average is {avg:.2f}")
    elif avg >= 70 and avg <= 84:
        print(f"Good effort, but you could do better. Your average is {avg:.2f}")
    else:
        print(f"You need to study harder next time. Your average is {avg:.2f}")


# Main function
def main():
    # Get the average from the get_average function
    avg = get_average()

    # Call average to show the result
    check_average(avg)


# run the program
main()
