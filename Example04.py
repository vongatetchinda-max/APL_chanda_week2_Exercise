age = 20
is_registered = True

meets_age_requirement = age >= 18

is_eligible = meets_age_requirement and is_registered
meets_any_requirement = meets_age_requirement or is_registered
not_registered = not is_registered

print("Meets age requirement:", meets_age_requirement)
print("Is eligible:", is_eligible)
print("Eligible to particitipate:", is_eligible)
print("Meets at least onerequirement:", meets_any_requirement)
print("Not registered:", not_registered)

