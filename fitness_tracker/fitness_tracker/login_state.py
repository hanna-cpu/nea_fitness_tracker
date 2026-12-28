"""Backend logic for the Login page (login_page.py).
Here we do the actual work of checking the user's credentials against the database, and storing the logged-in state if successful.

We use app_state.py to store the logged-in state, so that it can be accessed from any page in the app. This is how we know whether to show the Login/Register buttons or the Logout button in the nav bar.
all other backend classes are all childred of the app_state.py class. they inherit all the variables and methods from app_state.py class.


"""

import reflex as rx

from . import db
from .app_state import State


class LoginState(State):
    # These hold whatever the user has typed into the two input boxes.
    login_email: str = ""
    login_password: str = ""
    # Shown as a red error message when a login attempt fails.
    error: str = ""

    def set_login_email(self, value: str):
        self.login_email = value

    def set_login_password(self, value: str):
        self.login_password = value

    def check_already_logged_in(self):
        #Runs when the Login page loads. If the user is already logged in,
        #there's no reason to show them the login form again - send them  to Home instead.
        
        if self.user_id > 0:
            return rx.redirect("/home")

    def handle_login(self):
        #Runs when the Login button is clicked , basically we are calling the method from db.py file to check if the 
        # email and password are correct. if they are correct, it redirects to home page otherwise it shows error message.   

        self.error = ""
        try:
            user = db.authenticate_user(self.login_email, self.login_password)
        except db.InvalidCredentialsError as e:
            self.error = str(e)
            return

        # Here store who's logged in parent class variables (user_id and name) so that the rest of the app
        #  knows the user is logged in.  This is very important part that we store these data in that parent class
        self.user_id = user["user_id"]
        self.name = user["name"]

        # Here we redirect the user after sucessfull authentication to the home page. 
        # that /home we already defined that in fitness_tracker.py file. 
        
        return rx.redirect("/home")
