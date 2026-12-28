""" Reflex web app starting point 

I have built this project based 2 files per web page. 
    1) a _page.py file that contains the components of UI that Reflex use to build UI
    2) a _state.py file that contains the state class that Reflex uses to manage the state of the page or better calling it backend

This is the file Reflex Web framework  actually runs. 
it just imports every page's component function and state class, sets the app-wide theme and registers each page against a
URL route. 

on_load is the function that Reflex calls automatically the moment a page's URL is opened that's how each page loads its own data
from the database before the user sees anything. 
"""

import reflex as rx
# Importing the pages and states
from .account_settings_page import account_settings
from .account_settings_state import AccountSettingsState
from .add_fitness_data_page import add_fitness_data
from .add_fitness_data_state import AddFitnessDataState
from .fitness_goals_page import fitness_goals
from .fitness_goals_state import FitnessGoalsState
from .history_page import history
from .history_state import HistoryState
from .home_page import home
from .home_state import HomeState
from .landing_page import landing
from .login_page import login
from .login_state import LoginState
from .register_page import register
from .register_state import RegisterState
from .app_state import State

# Here reflex builds the main app object
app = rx.App(
    theme=rx.theme(
        accent_color="violet",  # buttons, links, headings etc. all use this colour by default
        gray_color="slate",     # the neutral colour used for backgrounds/borders/text
        radius="large",         # rounded corners app-wide
    )
)


# Below it adds pages to the main object we just built. 

# Public pages - no login required
app.add_page(landing, route="/") # This is the landing page that users see when they first visit the site. It has no on_load function because it doesn't need to load any data from the database.

app.add_page(login, route="/login", on_load=LoginState.check_already_logged_in)
app.add_page(register, route="/register", on_load=RegisterState.check_already_logged_in)


# Logged-in pages - each on_load list runs that page's own data-loading function, plus State.refresh_notifications so the nav bar's bell icon is
app.add_page(home, route="/home", on_load=HomeState.load_home)
app.add_page(
    account_settings,
    route="/account-settings",
    on_load=[AccountSettingsState.load_user, State.refresh_notifications],
)
app.add_page(
    add_fitness_data,
    route="/add-fitness-data",
    on_load=[AddFitnessDataState.load_defaults, State.refresh_notifications],
)
app.add_page(
    fitness_goals,
    route="/fitness-goals",
    on_load=[FitnessGoalsState.load_goals, State.refresh_notifications],
)
app.add_page(
    history,
    route="/history",
    on_load=[HistoryState.load_history, State.refresh_notifications],
)
