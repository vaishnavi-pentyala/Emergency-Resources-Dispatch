n = int(input("Enter number of requests: "))
requests = []
for i in range(n):
    value = int(input(f"Enter request {i+1}: "))
    requests.append(value)
user_name = input("Enter your user name: ")
user_name_without_spaces = user_name.replace(" ", "")
L = len(user_name_without_spaces)
PLI = L % 3
print("\nLength of Name (L):", L)
print("PLI Value:", PLI)
low = []
moderate = []
high = []
invalid = []
no_demand = []
t_valid = 0
for r in requests:
    if r < 0:
        invalid.append(r)

    elif r == 0:
        no_demand.append(r)
        t_valid += 1

    elif 1 <= r <= 20:
        low.append(r)
        t_valid += 1

    elif 21 <= r <= 50:
        moderate.append(r)
        t_valid += 1

    else:
        high.append(r)
        t_valid += 1
print("\n--- Before Filtering ---")
print("Low Demand:", low)
print("Moderate Demand:", moderate)
print("High Demand:", high)
print("No Demand:", no_demand)
print("Invalid Requests:", invalid)
removed_count = 0
if PLI == 0 and t_valid > 2:
    removed_count = len(low)
    low = []

elif PLI == 1 and t_valid > 2:
    removed_count = len(high)
    high = []

elif PLI == 2 and t_valid > 2:
    removed_count = len(low) + len(high)
    low = []
    high = []
print("\n---- After Filtering ----")
print("Low Demand:", low)
print("Moderate Demand:", moderate)
print("High Demand:", high)
print("No Demand:", no_demand)
print("Invalid Requests:", invalid)
print("Total Valid Requests:", t_valid)
print("Requests Removed due to PLI:", removed_count)
