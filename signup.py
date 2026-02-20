from pyscript import document

def verify_account(event):
    # this is to get the values entered by the user in the form fields
    username = document.getElementById("username").value
    password = document.getElementById("password").value
    result_div = document.getElementById("result")

    # this creates a list to collect all the error messages
    # this allows us to show multiple problems at once instead of stopping at the first error. 
    # for example: if the user has only 6 characters in their username, and 10 characters in their password but it doesn't contain a number, then it means that 2 conditions were not met
    errors = []

    # USERNAME CHECKING:
    # rule: Username must be at least 7 characters long
    # we use len() to count the number of characters in the string
    if len(username) < 7:
        errors.append("❌ Username too short! Your username must be at least 7 characters long.")

    # PASSWORD LENGTH CHECKER:
    # rule: Password must be at least 10 characters long
    # again, len() is used to check the total number of characters
    if len(password) < 10:
        errors.append("❌ Password too short! Your password must be at least 10 characters long.")

    # PASSWORD LETTER CHECK:
    # rule: Password must contain at least ONE letter
    # we use any() with isalpha() to check if there is at least ONE alphabetic character
    # any() returns True if at least one character in the password satisfies isalpha()
    if not any(ch.isalpha() for ch in password):
        errors.append("❌ Password must contain at least ONE LETTER.")

    # PASSWORD NUMBER CHECKER:
    # rule: Password must contain at least ONE number
    # we use any() with isdigit() to check if there is at least ONE numeric character
    # any() returns True if at least one character in the password satisfies isdigit()
    if not any(ch.isdigit() for ch in password):
        errors.append("❌ Password must contain at least ONE NUMBER.")

    # RESULTS:
    # if the errors list has items, it means one or more rules were broken
    # we join all error messages with line breaks so they appear clearly on the webpage 
    if errors:
        result_div.innerHTML = "<br>".join(errors)
    else:
        # If there were no errors found, then every condition has been met and satisfied :D
        result_div.innerHTML = "🎉 Congratulations! Your account has been successfully created."
