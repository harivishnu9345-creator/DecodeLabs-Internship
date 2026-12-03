total = 0
while True:
    try:
        new_expense = float(input("ENTER AN AMOUNT TO ADD TO THE TOTAL (OR TYPE 'DONE' TO FINISH): "))
        total += new_expense
    except ValueError:
        print("PROGRAM TERMINATED")
        break
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        break
print(f"Total expenses: {total}")
