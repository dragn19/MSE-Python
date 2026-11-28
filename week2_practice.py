project_name = input("Insert the project name: ")
bug_id = input("Insert the bug ID: ")
bug_desc = input("Insert the bug description: ")
bug_sev = int(input("Insert the bug severity (1-5): "))
fix_hours = float(input("Insert the estimated hours required to fix the bug: "))
dev_rate = float(input("Insert the developer's hourly rate: "))
repro = input("Insert whether the bug is reproducable (yes or no): ")

est_fix_cost = fix_hours * dev_rate
test_time = 0.25 * fix_hours
est_dev_time = 0.75 * fix_hours

print(f"------Bug Report------\nProject Name: {project_name.capitalize()}\nBug ID: {bug_id}\nBug Description: {bug_desc.capitalize()}")
if bug_sev >= 4:
    print(f"The bug is critical! (Severity {bug_sev})")
elif bug_sev < 4:
    print(f"Bug Severity: {bug_sev}")
if fix_hours > 8:
    print(f"Fixing the bug requires more than 8 hours! (about {fix_hours} hours)")
elif fix_hours <= 8:
    print(f"Estimated fix time: {fix_hours} hours")
if est_fix_cost > 1000:
    print(f"The total estimated cost exceeds $1000 (about ${est_fix_cost})")
elif est_fix_cost <= 1000:
    print(f"Total estimated cost: ${est_fix_cost}")
print(f"Estimated development time: {est_dev_time} hours\nEstimated testing time: {test_time} hours")
if bug_sev >= 4 and repro == "yes":
    print(f"The bug requires attention!")
elif repro == "yes":
    print(f"The bug is producable")
elif repro == "no":
    print(f"The bug is not producable")