# Contact Manager

A Python command-line program that displays four sample contacts, looks up phone numbers by name, and counts simulated calls. It runs entirely in the terminal and never places a real call.

## Run the program

Download `Contact_manager_project.py` and open a terminal in the folder where you saved it. You’ll need Python 3.6 or newer. No extra packages are required.

On Windows, run the following command with the Python launcher.

```powershell
py Contact_manager_project.py
```

On macOS or Linux, run the following command.

```bash
python3 Contact_manager_project.py
```

## Try it

Enter a name exactly as it appears in the list. Names are case-sensitive, so `Mom` works and `mom` doesn’t. Type `quit` to see the total number of successful calls for the session.

```text
===== Contact List =====
Mom: 555-0123
Dad: 555-0124
Best Friend: 555-0125
Pizza Place: 555-7777

You have 4 contacts.

Who do you want to call? Mom
Calling Mom at 555-0123...

Who do you want to call? Alex
Contact not found.

Who do you want to call? Pizza Place
Calling Pizza Place at 555-7777...

Who do you want to call? quit

You made 2 calls. Goodbye!
```

## How it works

I used a Python dictionary to pair each name with a phone number and split the program into three functions.

- `display_contacts()` prints the saved names and numbers.
- `find_contact()` returns the matching phone number or `None` if the name is missing.
- `call_contact()` prints the result and returns `True` or `False` so the main loop knows whether to count the call.

In the example above, the lookup for Alex fails, so only two of the three attempts count. The counter resets each time the program starts.

## Ideas for future improvements

- Allow searches regardless of capitalization.
- Let users add, edit, and delete contacts.
- Save contacts to a JSON file so changes persist between sessions.
